# Fusion-360-Plugin — Skelett

**Ehrlicher Stand:** Das ist ein Skelett (Issue #9, FAHRPLAN Phase 2,
ADR-0003), kein fertiges Plugin. Es ist **nicht in Fusion getestet** —
erster Livetest steht aus. Was hier liegt, ist die testbare Logik plus
eine dünne Fusion-Schale.

## Was geht (vorbereitet)

- **Ein Toolbar-Knopf, eine HTML-Palette** mit drei Bereichen:
  Presets / Status / Eigenbau.
- **Presets:** Katalog aller 11 offiziellen Dateien (46 Größen,
  SortOrder 201–299) plus 3 experimental (300–399, nur per Opt-in).
  Installation per Klick mit Kollisionsprüfung (`<Name>`/SortOrder
  gegen den Zielordner), Backup und „nie fremde Dateien überschreiben“.
- **ThreadKeeper zuerst:** Wird ThreadKeeper erkannt, landen die Dateien
  in seinem `Threads/`-Ordner und er stellt sie nach Fusion-Updates
  wieder her. Ohne ThreadKeeper: Fallback-Ordner `installed-threads/`
  neben dem Add-in, **kein** Auto-Sync in Fusions ThreadData.
  Nie beide gleichzeitig — doppelte `<Name>` können Fusions
  Gewindeliste unbrauchbar machen.
- **Status:** Palette zeigt je Preset, ob es im Zielordner schon liegt,
  plus Zielordner und Neustart-Hinweis.

## Was nicht geht (und nicht versprochen wird)

- **Eigenbau ist nicht aktiv.** Die Palette zeigt den Bereich als
  deaktiviert. Erst kommt der geteilte Rechnerkern aus
  `tools/build_thread.py` (eine Formel), dann Eigenbau mit Vorschau
  und Validator. `core.validate_user_thread` prüft schon Name/Band
  (400–499, `user_*.xml`), erzeugt aber keine XML.
- Kein eigener Sync, kein ThreadKeeper-Fork, keine Materialtabellen.
- **Neustart nötig:** Gewinde erscheinen erst nach komplettem
  Fusion-Neustart. Das gilt auch mit Add-in (§ 5 der Verfassung).

## Aufbau

```text
plugin/Fusion360CustomThread/
  Fusion360CustomThread.manifest   Add-in-Manifest (Python, Stdlib)
  Fusion360CustomThread.py         duenne Fusion-Schale (Knopf, Palette)
  core.py                          reine Logik, ohne Fusion testbar
  palette/index.html               HTML-Palette (Presets/Status/Eigenbau)
  presets/presets.json             Katalog, aus threads/+experimental/ erzeugt
```

Preset-XMLs werden im Repo-Layout aus `../../threads` (und opt-in
`../../experimental`) gelesen; für ein Release-ZIP gehören sie zusätzlich
nach `presets/` kopiert. `tests/test_plugin_core.py` prüft, dass der
Katalog zum Baum passt.

## Ausprobieren (Entwickler, ungetestet)

1. Ordner `Fusion360CustomThread/` in Fusions Add-ins-Ordner kopieren
   (oder per *Scripts and Add-Ins* → *Add-Ins* → Ordner hinzufügen).
2. Add-in starten, Knopf **Custom Threads (3D-Print)** in der
   Utilities-Leiste öffnen.
3. Presets installieren, Fusion **komplett neu starten**, Gewinde
   unter CREATE → Thread → Type prüfen.
4. Ergebnis als Kommentar in Issue #9 — besonders: Knopf sichtbar?
   Palette lädt? ThreadKeeper erkannt? Gewinde nach Neustart da?

## Tests

```bash
python -m unittest tests.test_plugin_core   # oder pytest tests/
```

Geprüft: SortOrder-Bänder, Namens-/SortOrder-Kollisionen mit
verständlicher Meldung, Experimental nur opt-in, Install-Plan mit
Backup und Idempotenz, ThreadKeeper-Erkennung, Katalog = Baum (46/11).
Nicht geprüft: alles, was echtes Fusion braucht.
