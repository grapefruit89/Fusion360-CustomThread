"""Reine Logik des Plugin-Skeletts - nur Python-Stdlib, kein Fusion-Import.

Alles hier ist ohne Fusion testbar (tests/test_plugin_core.py). Die
Fusion-Schale (Fusion360CustomThread.py) ruft nur diese Funktionen auf.

Regeln (FAHRPLAN Nummerierung, ADR-0003, Verfassung § 7):
- SortOrder-Baender: 201-299 Presets, 300-399 experimental (nur opt-in),
  400-499 Nutzergewinde (user_*.xml), >=500 Reserve.
- Vor jedem Schreiben <Name>/SortOrder gegen den Zielordner pruefen.
  Eine Kollision kann Fusions komplette Gewindeliste unbrauchbar machen.
- Nie fremde Dateien ueberschreiben; Backup vor dem Schreiben.
- ThreadKeeper erkannt -> dorthin schreiben und ihm das Wiederherstellen
  ueberlassen. Nie beide synchronisieren (doppelte <Name>).
- Nach dem Schreiben: Fusion-Neustart noetig (Fusions Architektur, § 5).
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

BANDS = {
    "preset": (201, 299),
    "experimental": (300, 399),
    "user": (400, 499),
}

RESTART_HINT = ("Gewinde erscheinen erst nach einem kompletten Neustart von "
                "Fusion (beenden und neu starten, nicht nur Dokument "
                "schliessen). Das ist Fusions Architektur, kein Fehler.")


def band_of(sort_order: int) -> str | None:
    for name, (lo, hi) in BANDS.items():
        if lo <= sort_order <= hi:
            return name
    return None


@dataclass
class ThreadFile:
    path: Path
    name: str
    custom_name: str
    sort_order: int
    experimental: bool = False

    @property
    def band(self) -> str | None:
        return band_of(self.sort_order)


def parse_thread_xml(path: str | Path) -> ThreadFile:
    """Name/CustomName/SortOrder aus einer Gewinde-XML lesen."""
    path = Path(path)
    root = ET.parse(path).getroot()
    if root.tag != "ThreadType":
        raise ValueError(f"{path.name}: Wurzelelement ist <{root.tag}>, "
                         "erwartet <ThreadType> - keine Fusion-Gewindedatei.")
    name = (root.findtext("Name") or "").strip()
    if not name or " " in name:
        raise ValueError(f"{path.name}: <Name>{name!r}</Name> fehlt oder "
                         "enthaelt Leerzeichen.")
    try:
        sort_order = int((root.findtext("SortOrder") or "").strip())
    except ValueError as exc:
        raise ValueError(f"{path.name}: <SortOrder> ist keine Zahl.") from exc
    custom = (root.findtext("CustomName") or "").strip()
    return ThreadFile(path=path, name=name, custom_name=custom,
                      sort_order=sort_order,
                      experimental=band_of(sort_order) == "experimental")


def scan_folder(folder: str | Path) -> list[ThreadFile]:
    folder = Path(folder)
    if not folder.is_dir():
        return []
    return [parse_thread_xml(p) for p in sorted(folder.glob("*.xml"))]


def load_catalogue(catalogue_path: str | Path) -> list[dict]:
    data = json.loads(Path(catalogue_path).read_text(encoding="utf-8"))
    if data.get("schema") != "preset-catalogue/1":
        raise ValueError("presets.json: unbekanntes Schema "
                         f"{data.get('schema')!r}, erwartet 'preset-catalogue/1'.")
    return data["presets"]


def check_collisions(incoming: list[ThreadFile],
                     existing: list[ThreadFile]) -> list[str]:
    """Fehlerliste; leer = sicher zu schreiben. Identische Datei
    (gleicher Name, gleicher Inhalt) ist kein Fehler, sondern 'schon da'."""
    errors: list[str] = []
    by_name = {t.name: t for t in existing}
    by_order = {t.sort_order: t for t in existing}
    seen_names: dict[str, ThreadFile] = {}
    seen_orders: dict[int, ThreadFile] = {}
    for t in incoming:
        if t.band is None:
            errors.append(
                f"{t.path.name}: SortOrder {t.sort_order} liegt in keinem "
                "Band (201-299 Presets, 300-399 experimental, 400-499 "
                "Nutzer). Nicht schreiben.")
        other = by_name.get(t.name)
        if other is not None and other.path.resolve() != t.path.resolve() \
                and _digest(other.path) != _digest(t.path):
            errors.append(
                f"<Name>{t.name}</Name> existiert schon in {other.path.name} "
                "mit anderem Inhalt - nicht ueberschreiben. Erst klaeren, "
                "welche Datei gilt.")
        other = by_order.get(t.sort_order)
        if other is not None and other.name != t.name:
            errors.append(
                f"SortOrder {t.sort_order} ist schon von {other.name} "
                f"({other.path.name}) belegt - Kollision kann Fusions "
                "Gewindeliste unbrauchbar machen.")
        if t.name in seen_names:
            errors.append(f"<Name>{t.name}</Name> kommt in der Auswahl "
                          "zweimal vor.")
        if t.sort_order in seen_orders and seen_orders[t.sort_order].name != t.name:
            errors.append(f"SortOrder {t.sort_order} kommt in der Auswahl "
                          "zweimal vor.")
        seen_names[t.name] = t
        seen_orders[t.sort_order] = t
    return errors


def _digest(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


@dataclass
class InstallPlan:
    target_dir: Path
    to_copy: list[ThreadFile] = field(default_factory=list)
    already_there: list[ThreadFile] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    via_threadkeeper: bool = False

    @property
    def ok(self) -> bool:
        return not self.errors

    def summary(self) -> str:
        lines = [f"Ziel: {self.target_dir}"
                 + (" (ThreadKeeper)" if self.via_threadkeeper else " (Fallback)"),
                 f"Neu: {len(self.to_copy)}, schon vorhanden: "
                 f"{len(self.already_there)}, Fehler: {len(self.errors)}"]
        lines += [f"  + {t.path.name} ({t.name}, SortOrder {t.sort_order})"
                  for t in self.to_copy]
        lines += [f"  = {t.path.name} (schon da, identisch)"
                  for t in self.already_there]
        lines += [f"  ! {e}" for e in self.errors]
        lines.append(RESTART_HINT)
        return "\n".join(lines)


def plan_install(incoming: list[ThreadFile], target_dir: str | Path,
                 include_experimental: bool = False,
                 via_threadkeeper: bool = False) -> InstallPlan:
    """Plan bauen, nichts schreiben. Experimental nur auf ausdruecklichen
    Wunsch (include_experimental), sonst still ausgelassen und gezaehlt."""
    target = Path(target_dir)
    selected = [t for t in incoming
                if include_experimental or t.band != "experimental"]
    existing = scan_folder(target)
    plan = InstallPlan(target_dir=target, via_threadkeeper=via_threadkeeper)
    plan.errors = check_collisions(selected, existing)
    existing_by_name = {t.name: t for t in existing}
    for t in selected:
        other = existing_by_name.get(t.name)
        if other is not None and _digest(other.path) == _digest(t.path):
            plan.already_there.append(t)
        elif not plan.errors:
            plan.to_copy.append(t)
    if plan.errors:
        plan.to_copy = []
    return plan


def apply_install(plan: InstallPlan, backup: bool = True) -> list[Path]:
    """Plan ausfuehren: Backup des Zielordners, dann kopieren.
    Ueberschreibt nie eine Datei mit anderem Inhalt (Plan-Fehler)."""
    if not plan.ok:
        raise ValueError("Plan hat Fehler, es wird nichts geschrieben:\n"
                         + "\n".join(plan.errors))
    plan.target_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    if backup and plan.to_copy:
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        backup_dir = plan.target_dir / f".backup-{stamp}"
        backup_dir.mkdir(exist_ok=True)
        for t in plan.to_copy:
            dest = plan.target_dir / t.path.name
            if dest.exists():
                shutil.copy2(dest, backup_dir / dest.name)
    for t in plan.to_copy:
        dest = plan.target_dir / t.path.name
        if dest.exists() and _digest(dest) != _digest(t.path):
            raise ValueError(f"{dest.name} existiert mit anderem Inhalt - "
                             "abgebrochen, nichts ueberschrieben.")
        shutil.copy2(t.path, dest)
        written.append(dest)
    return written


def detect_threadkeeper(search_roots: list[str | Path] | None = None) -> Path | None:
    """ThreadKeepers Threads/-Ordner suchen. Reihenfolge: Umgebungsvariable
    THREADKEEPER_DIR, dann uebergebene Wurzeln (Ordner namens ThreadKeeper
    mit Threads/ darin, oder direkt ein Threads/-Ordner daneben).
    Gibt None zurueck statt zu raten - dann gilt der Fallback."""
    env = os.environ.get("THREADKEEPER_DIR")
    candidates: list[Path] = []
    if env:
        candidates.append(Path(env))
    for root in search_roots or []:
        root = Path(root)
        candidates += [root / "ThreadKeeper", root]
    for cand in candidates:
        threads = cand / "Threads" if cand.name != "Threads" else cand
        if threads.is_dir() and (cand.name in ("ThreadKeeper", "Threads")
                                 or env):
            return threads
    return None


def next_free_sort_order(band: str, existing: list[ThreadFile]) -> int:
    if band not in BANDS:
        raise ValueError(f"Unbekanntes Band {band!r}, erlaubt: "
                         f"{', '.join(BANDS)}.")
    lo, hi = BANDS[band]
    used = {t.sort_order for t in existing}
    for order in range(lo, hi + 1):
        if order not in used:
            return order
    raise ValueError(f"Band {band} ({lo}-{hi}) ist voll - keine freie "
                     "SortOrder. Erst alte Gewinde entfernen.")


def validate_user_thread(name: str, sort_order: int,
                         existing: list[ThreadFile]) -> list[str]:
    """Eigenbau-Vorbereitung (noch kein Generator): Name/SortOrder fuer ein
    kuenftiges user_*.xml pruefen, bevor irgendetwas geschrieben wird."""
    errors: list[str] = []
    if not name or " " in name:
        errors.append("<Name> darf nicht leer sein und keine Leerzeichen "
                      "enthalten.")
    if band_of(sort_order) != "user":
        errors.append(f"SortOrder {sort_order} liegt nicht im Nutzer-Band "
                      "400-499.")
    for t in existing:
        if t.name == name:
            errors.append(f"<Name>{name}</Name> existiert schon "
                          f"({t.path.name}).")
        if t.sort_order == sort_order:
            errors.append(f"SortOrder {sort_order} ist schon von {t.name} "
                          "belegt.")
    return errors


def preset_status(catalogue: list[dict],
                  existing: list[ThreadFile]) -> list[dict]:
    """Fuer die Palette: je Preset, ob es im Zielordner schon liegt."""
    have = {t.name for t in existing}
    return [{**p, "installed": p["name"] in have} for p in catalogue]
