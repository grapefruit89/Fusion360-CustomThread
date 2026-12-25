# Architekturentscheidungen (ADR)

Kurze Notizen zu Entscheidungen, die schwer rückgängig zu machen sind — jeweils mit dem
Kontext, den Alternativen und der Begründung. Wer später fragt „warum eigentlich so?",
soll die Antwort hier finden statt sie zu erraten.

| Nr | Entscheidung | Status |
|----|--------------|--------|
| [0001](0001-xml-statt-sweep.md) | Gewinde über XML statt Spirale + Sweep | ✅ angenommen |
| [0002](0002-sechs-toleranzklassen.md) | Sechs Toleranzklassen, zwei Fälle × drei Spielwerte | ✅ angenommen |
| [0003](0003-threadkeeper-statt-eigenem-keeper.md) | Add-in wird Importer, nicht zweiter Keeper | 📌 vorgeschlagen |
| [0004](0004-kein-autofix.md) | Validator repariert nicht selbsttätig | ✅ angenommen |
| [0005](0005-kein-exe-packaging.md) | Kein Packaging zu ausführbaren Dateien | ✅ angenommen |
| [0006](0006-experimental-ordner.md) | Unsichere Maße in `experimental/` | ✅ angenommen |
| [0007](0007-ki-recherchiert-rechner-rechnet.md) | KI recherchiert, Rechner rechnet | ✅ angenommen |
| [0008](0008-web-rechner.md) | Web-Rechner als Hauptweg für Endnutzer | 📌 vorgeschlagen |
| [0009](0009-dateioperationen.md) | Regeln für Dateioperationen, aus ThreadKeepers Fehlern | ✅ angenommen |
| [0010](0010-eine-rezept-pipeline.md) | Eine Rezept-Pipeline: TOML ist die Wahrheit, JSON ist Legacy-Eingabe | 📌 vorgeschlagen |

**Status:** 📌 vorgeschlagen · ✅ angenommen · ⛔ verworfen · 🔄 ersetzt durch …
