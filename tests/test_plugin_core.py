"""Tests fuer die reine Plugin-Logik (Issue #9, Skelett).

Kein Fusion noetig: core.py ist nur Stdlib. pytest- und unittest-tauglich.
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "plugin" / "Fusion360CustomThread"))

import core  # noqa: E402

XML = """<?xml version="1.0" encoding="UTF-8"?>
<ThreadType>
  <Name>{name}</Name>
  <CustomName>[3D-Print] {name}</CustomName>
  <Unit>mm</Unit>
  <Angle>60</Angle>
  <SortOrder>{order}</SortOrder>
</ThreadType>
"""


def write_xml(folder: Path, filename: str, name: str, order: int) -> Path:
    path = folder / filename
    path.write_text(XML.format(name=name, order=order), encoding="utf-8")
    return path


class TestBands(unittest.TestCase):
    def test_bands(self):
        self.assertEqual(core.band_of(201), "preset")
        self.assertEqual(core.band_of(299), "preset")
        self.assertEqual(core.band_of(301), "experimental")
        self.assertEqual(core.band_of(401), "user")
        self.assertIsNone(core.band_of(63))    # Autodesk-Band
        self.assertIsNone(core.band_of(500))   # Reserve

    def test_next_free_sort_order(self):
        with tempfile.TemporaryDirectory() as td:
            folder = Path(td)
            write_xml(folder, "a.xml", "A_3DPrint", 400)
            write_xml(folder, "b.xml", "B_3DPrint", 402)
            existing = core.scan_folder(folder)
            self.assertEqual(core.next_free_sort_order("user", existing), 401)
            with self.assertRaises(ValueError):
                core.next_free_sort_order("nope", existing)


class TestCollisions(unittest.TestCase):
    def test_name_and_order_collision_named(self):
        with tempfile.TemporaryDirectory() as td:
            src, dst = Path(td) / "src", Path(td) / "dst"
            src.mkdir(); dst.mkdir()
            write_xml(dst, "old.xml", "Same_3DPrint", 210)
            incoming = [core.parse_thread_xml(
                write_xml(src, "new.xml", "Same_3DPrint", 211))]
            errors = core.check_collisions(incoming, core.scan_folder(dst))
            self.assertTrue(any("Same_3DPrint" in e for e in errors))

            incoming = [core.parse_thread_xml(
                write_xml(src, "other.xml", "Other_3DPrint", 210))]
            errors = core.check_collisions(incoming, core.scan_folder(dst))
            self.assertTrue(any("SortOrder 210" in e for e in errors))

    def test_out_of_band_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            folder = Path(td)
            incoming = [core.parse_thread_xml(
                write_xml(folder, "x.xml", "X_3DPrint", 63))]
            errors = core.check_collisions(incoming, [])
            self.assertTrue(any("keinem" in e and "Band" in e for e in errors))


class TestInstallPlan(unittest.TestCase):
    def _setup(self, td):
        src, dst = Path(td) / "src", Path(td) / "dst"
        src.mkdir(); dst.mkdir()
        write_xml(src, "01_A.xml", "A_3DPrint", 201)
        write_xml(src, "301_E.xml", "E_3DPrint", 301)
        return src, dst

    def test_experimental_excluded_by_default(self):
        with tempfile.TemporaryDirectory() as td:
            src, dst = self._setup(td)
            plan = core.plan_install(core.scan_folder(src), dst)
            self.assertTrue(plan.ok)
            self.assertEqual([t.name for t in plan.to_copy], ["A_3DPrint"])
            plan = core.plan_install(core.scan_folder(src), dst,
                                     include_experimental=True)
            self.assertEqual(len(plan.to_copy), 2)

    def test_apply_copies_with_backup_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as td:
            src, dst = self._setup(td)
            plan = core.plan_install(core.scan_folder(src), dst)
            written = core.apply_install(plan)
            self.assertEqual([p.name for p in written], ["01_A.xml"])
            self.assertTrue(list(dst.glob(".backup-*")))
            plan2 = core.plan_install(core.scan_folder(src), dst)
            self.assertEqual(len(plan2.already_there), 1)
            self.assertEqual(plan2.to_copy, [])
            self.assertIn("Neustart", plan2.summary())

    def test_apply_refuses_on_collision(self):
        with tempfile.TemporaryDirectory() as td:
            src, dst = self._setup(td)
            write_xml(dst, "foreign.xml", "A_3DPrint", 250)
            plan = core.plan_install(core.scan_folder(src), dst)
            self.assertFalse(plan.ok)
            with self.assertRaises(ValueError):
                core.apply_install(plan)
            self.assertFalse((dst / "01_A.xml").exists())


class TestThreadKeeperAndUser(unittest.TestCase):
    def test_detect_threadkeeper(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.assertIsNone(core.detect_threadkeeper([root]))
            threads = root / "ThreadKeeper" / "Threads"
            threads.mkdir(parents=True)
            self.assertEqual(core.detect_threadkeeper([root]), threads)

    def test_validate_user_thread(self):
        self.assertEqual(core.validate_user_thread("Mein_3DPrint", 401, []), [])
        errors = core.validate_user_thread("Mit Leerzeichen", 210, [])
        self.assertEqual(len(errors), 2)


class TestCatalogueMatchesRepo(unittest.TestCase):
    def test_presets_json_matches_xml_files(self):
        catalogue = core.load_catalogue(
            ROOT / "plugin" / "Fusion360CustomThread" / "presets" / "presets.json")
        on_disk = {}
        for folder in ("threads", "experimental"):
            for t in core.scan_folder(ROOT / folder):
                on_disk[t.name] = t
        self.assertEqual({p["name"] for p in catalogue}, set(on_disk))
        for p in catalogue:
            t = on_disk[p["name"]]
            self.assertEqual(p["sort_order"], t.sort_order, p["name"])
            self.assertEqual(p["experimental"], t.band == "experimental")
        official = [p for p in catalogue if not p["experimental"]]
        self.assertEqual(sum(p["sizes"] for p in official), 46)
        self.assertEqual(len(official), 11)


if __name__ == "__main__":
    unittest.main()
