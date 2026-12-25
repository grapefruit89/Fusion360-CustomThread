"""Tests fuer den echten Rechner tools/build_thread.py (Issue #7).

Laeuft unter pytest (CI) und unittest (lokal ohne Zusatzpakete):
    python -m pytest tests/test_build_thread.py
    python -m unittest tests.test_build_thread

Der Kern: Klassenbeschriftung = tatsaechliches Spiel. Genau der Test,
der den Einseiten-Bug (innen auf Nennmass bei "gegen echtes Teil")
gefangen haette.
"""

from __future__ import annotations

import sys
import unittest
import xml.etree.ElementTree as ET
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_thread as bt  # noqa: E402


def sample_recipe(sort_order=210):
    return {
        "name": "Test_3DPrint",
        "custom_name": "[3D-Print] Test",
        "filename": "99_Test.xml",
        "unit": "mm",
        "angle": 60,
        "profile": "iso-metric",
        "sort_order": sort_order,
        "size": [{
            "designation": "M42x1 (T2)", "ctd": "M42x1",
            "nominal": 42, "pitch": 1,
        }],
    }


class TestClearanceModel(unittest.TestCase):
    def test_real_case_full_delta_both_sides(self):
        classes = dict(bt.build_classes([D("0.15")], ["real"], []))
        self.assertEqual(classes["0.15 mm - Standard (gegen echtes Teil)"], D("0.15"))

    def test_both_printed_half_delta(self):
        classes = dict(bt.build_classes([D("0.15")], ["both"], []))
        self.assertEqual(classes["0.15 mm - Standard (beide gedruckt)"], D("0.075"))

    def test_six_default_classes(self):
        classes = bt.build_classes(list(bt.DEFAULT_CLEARANCES),
                                   list(bt.DEFAULT_CASES), [])
        self.assertEqual(len(classes), 6)


class TestBuildXml(unittest.TestCase):
    def setUp(self):
        self.root = ET.fromstring(bt.build(sample_recipe(), []))

    def threads(self):
        out = {}
        for th in self.root.iter("Thread"):
            out[(th.findtext("Class"), th.findtext("Gender"))] = th
        return out

    def test_six_classes_both_genders(self):
        self.assertEqual(len(self.threads()), 12)

    def test_internal_real_is_nominal_plus_delta(self):
        # Der Einseiten-Bug: internal stand auf Nennmass 42 statt 42.15.
        th = self.threads()[("0.15 mm - Standard (gegen echtes Teil)", "internal")]
        self.assertEqual(D(th.findtext("MajorDia")), D("42.15"))

    def test_external_real_is_nominal_minus_delta(self):
        th = self.threads()[("0.15 mm - Standard (gegen echtes Teil)", "external")]
        self.assertEqual(D(th.findtext("MajorDia")), D("41.85"))

    def test_both_printed_splits_delta(self):
        th = self.threads()[("0.15 mm - Standard (beide gedruckt)", "internal")]
        self.assertEqual(D(th.findtext("MajorDia")), D("42.075"))
        th = self.threads()[("0.15 mm - Standard (beide gedruckt)", "external")]
        self.assertEqual(D(th.findtext("MajorDia")), D("41.925"))

    def test_label_matches_actual_clearance(self):
        by = self.threads()
        for cls in {c for c, _ in by}:
            claimed = D(cls.split(" ")[0])
            diff = (D(by[(cls, "internal")].findtext("MajorDia"))
                    - D(by[(cls, "external")].findtext("MajorDia")))
            expected = claimed if "beide gedruckt" in cls else claimed * 2
            self.assertEqual(diff, expected, cls)

    def test_major_pitch_minor_order_and_iso_depth(self):
        # iso-metric M42x1: PitchDia nominal 41.35, nicht 41.675 (halbe Tiefe).
        th = self.threads()[("0.15 mm - Standard (gegen echtes Teil)", "internal")]
        ma, pi, mi = (D(th.findtext(t)) for t in
                      ("MajorDia", "PitchDia", "MinorDia"))
        self.assertTrue(ma > pi > mi)
        self.assertEqual(pi - D("0.15"), D("41.35"))

    def test_sort_order_below_200_rejected(self):
        with self.assertRaises(bt.RecipeError):
            bt.build(sample_recipe(sort_order=63), [])


class TestRecipeCoverage(unittest.TestCase):
    """Hand-XML ohne Rezept ist ein eigener, benannter Fehler (Issue #7)."""

    def test_every_thread_xml_has_recipe(self):
        for xml in sorted((ROOT / "threads").glob("*.xml")):
            recipe = ROOT / "recipes" / (xml.stem + ".toml")
            self.assertTrue(recipe.is_file(),
                            f"Hand-XML ohne Rezept: threads/{xml.name} "
                            f"braucht recipes/{xml.stem}.toml")

    def test_every_experimental_xml_has_recipe(self):
        for xml in sorted((ROOT / "experimental").glob("*.xml")):
            recipe = ROOT / "experimental" / (xml.stem + ".toml")
            self.assertTrue(recipe.is_file(),
                            f"Hand-XML ohne Rezept: experimental/{xml.name} "
                            f"braucht experimental/{xml.stem}.toml")

    def test_xml_is_bit_identical_to_recipe(self):
        pairs = [(ROOT / "recipes", ROOT / "threads"),
                 (ROOT / "experimental", ROOT / "experimental")]
        for recipe_dir, xml_dir in pairs:
            for toml in sorted(recipe_dir.glob("*.toml")):
                recipe = bt.load_recipe(toml.read_text(encoding="utf-8"))
                xml = xml_dir / recipe["filename"]
                self.assertEqual(bt.build(recipe, []),
                                 xml.read_text(encoding="utf-8"),
                                 f"{xml} weicht von {toml} ab")


class TestWebCalculatorParity(unittest.TestCase):
    """Struktur-Check (kein JS-Lauf): Web-Rechner nutzt dasselbe
    Spielmodell wie build_thread.py, ADR-0010 / Issue #6."""

    def test_int_factor_not_zero_for_real_case(self):
        html = (ROOT / "web" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn('intFactor = (caseVal === "real") ? 0.0', html)
        self.assertIn('intFactor = (caseVal === "real") ? 1.0 : 0.5', html)
        self.assertIn('extFactor = (caseVal === "real") ? 1.0 : 0.5', html)


if __name__ == "__main__":
    unittest.main()
