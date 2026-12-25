"""Fusion-360-Add-in (Skelett): ein Knopf, eine Palette.

Ehrlicher Stand (Issue #9, FAHRPLAN Phase 2, ADR-0003):
- Presets auflisten und per Klick installieren: vorbereitet.
  Ziel ist ThreadKeepers Threads/-Ordner, wenn erkannt; sonst ein
  Fallback-Ordner mit Backup. Nie beide (doppelte <Name>).
- Status (was liegt schon im Zielordner): vorbereitet.
- Eigenbau: in der Palette sichtbar, aber noch NICHT aktiv - kein
  Generator, keine falschen Versprechen. Erst Rechnerkern, dann Eigenbau.
- Nach dem Schreiben ist ein Fusion-Neustart noetig.

Die eigentliche Logik liegt in core.py (nur Stdlib, ohne Fusion testbar).
Diese Datei ist nur die duenne Fusion-Schale. Sie ist in dieser Umgebung
nicht in Fusion getestet worden - erster Livetest steht aus.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

try:  # Nur in Fusion vorhanden; ausserhalb bleibt das Modul importierbar.
    import adsk.core
    import adsk.fusion  # noqa: F401
except ImportError:  # pragma: no cover - kein Fusion in Tests/CI
    adsk = None

try:
    from . import core
except ImportError:  # Fusion laedt Add-ins als Skript, nicht als Paket.
    import core  # type: ignore

ADDIN_DIR = Path(__file__).resolve().parent
COMMAND_ID = "Fusion360CustomThread_ShowPalette"
PALETTE_ID = "Fusion360CustomThread_Palette"
_handlers = []  # Referenzen halten, sonst raeumt Fusion Handler weg.


def _preset_source_files(include_experimental: bool) -> list[core.ThreadFile]:
    """Preset-XMLs finden: gebuendelt (presets/) oder Repo-Layout
    (../../threads, ../../experimental). Fehlt beides, ehrlich melden."""
    files: list[core.ThreadFile] = []
    bundled = core.scan_folder(ADDIN_DIR / "presets")
    if bundled:
        return bundled
    files += core.scan_folder(ADDIN_DIR.parent.parent / "threads")
    if include_experimental:
        files += core.scan_folder(ADDIN_DIR.parent.parent / "experimental")
    return files


def _target_dir() -> tuple[Path, bool]:
    """(Zielordner, via_threadkeeper). Fallback ist ein eigener Ordner
    neben dem Add-in - er wird NICHT automatisch in Fusions ThreadData
    synchronisiert; das bleibt ThreadKeepers Aufgabe (ADR-0003)."""
    roots = [Path.home(), Path.home() / "Documents"]
    appdata = os.environ.get("APPDATA")
    if appdata:
        roots.append(Path(appdata) / "Autodesk" / "Autodesk Fusion 360" / "API")
    keeper = core.detect_threadkeeper(roots)
    if keeper is not None:
        return keeper, True
    return ADDIN_DIR / "installed-threads", False


def palette_state() -> dict:
    catalogue = core.load_catalogue(ADDIN_DIR / "presets" / "presets.json")
    target, via_keeper = _target_dir()
    existing = core.scan_folder(target)
    return {
        "presets": core.preset_status(catalogue, existing),
        "target_dir": str(target),
        "via_threadkeeper": via_keeper,
        "restart_hint": core.RESTART_HINT,
        "custom_active": False,
    }


def install_presets(include_experimental: bool = False) -> dict:
    target, via_keeper = _target_dir()
    incoming = _preset_source_files(include_experimental)
    if not incoming:
        return {"ok": False, "message": (
            "Keine Preset-XMLs gefunden (weder presets/ im Add-in noch "
            "../../threads im Repo). Nichts geschrieben.")}
    plan = core.plan_install(incoming, target,
                             include_experimental=include_experimental,
                             via_threadkeeper=via_keeper)
    if not plan.ok:
        return {"ok": False, "message": plan.summary()}
    written = core.apply_install(plan, backup=True)
    return {"ok": True, "written": [str(p) for p in written],
            "message": plan.summary()}


# --------------------------------------------------------------------------
# Fusion-Schale. Alles ab hier laeuft nur in Fusion.
# --------------------------------------------------------------------------

def run(context):  # noqa: ANN001 - Fusion-API
    if adsk is None:
        raise RuntimeError("Dieses Add-in laeuft nur in Autodesk Fusion.")
    app = adsk.core.Application.get()
    ui = app.userInterface
    cmd_def = ui.commandDefinitions.itemById(COMMAND_ID)
    if cmd_def is None:
        cmd_def = ui.commandDefinitions.addButtonDefinition(
            COMMAND_ID, "Custom Threads (3D-Print)",
            "Preset-Bibliothek: installieren und Status. "
            "Eigenbau noch nicht aktiv (Skelett).")
    handler = _CommandCreatedHandler(ui)
    cmd_def.commandCreated.add(handler)
    _handlers.append(handler)
    panel = ui.allToolbarPanels.itemById("SolidScriptsAddinsPanel")
    if panel is not None and panel.controls.itemById(COMMAND_ID) is None:
        panel.controls.addCommand(cmd_def)


def stop(context):  # noqa: ANN001 - Fusion-API
    if adsk is None:
        return
    ui = adsk.core.Application.get().userInterface
    panel = ui.allToolbarPanels.itemById("SolidScriptsAddinsPanel")
    if panel is not None:
        control = panel.controls.itemById(COMMAND_ID)
        if control is not None:
            control.deleteMe()
    palette = ui.palettes.itemById(PALETTE_ID)
    if palette is not None:
        palette.deleteMe()
    _handlers.clear()


if adsk is not None:  # pragma: no cover - nur in Fusion definiert

    class _CommandCreatedHandler(adsk.core.CommandCreatedEventHandler):
        def __init__(self, ui):
            super().__init__()
            self.ui = ui

        def notify(self, args):  # noqa: ANN001
            palette = self.ui.palettes.itemById(PALETTE_ID)
            if palette is None:
                html = (ADDIN_DIR / "palette" / "index.html").as_uri()
                palette = self.ui.palettes.add(
                    PALETTE_ID, "Custom Threads (3D-Print)", html,
                    True, True, True, 420, 640)
                handler = _PaletteHandler(palette)
                palette.incomingFromHTML.add(handler)
                _handlers.append(handler)
            palette.isVisible = True
            palette.sendInfoToHTML("state", json.dumps(palette_state()))

    class _PaletteHandler(adsk.core.HTMLEventHandler):
        def __init__(self, palette):
            super().__init__()
            self.palette = palette

        def notify(self, args):  # noqa: ANN001
            action = args.action
            data = json.loads(args.data or "{}")
            if action == "install_presets":
                result = install_presets(
                    include_experimental=bool(data.get("experimental")))
                self.palette.sendInfoToHTML("result", json.dumps(result))
                self.palette.sendInfoToHTML(
                    "state", json.dumps(palette_state()))
            elif action == "refresh":
                self.palette.sendInfoToHTML(
                    "state", json.dumps(palette_state()))
            # "custom_*" bewusst unbeantwortet: Eigenbau ist noch nicht
            # aktiv, die Palette sagt das auch so.
