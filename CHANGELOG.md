# Changelog

Alle nennenswerten Änderungen an diesem Projekt.
Format nach [Keep a Changelog](https://keepachangelog.com/de/1.1.0/).

## [Unreleased]

### Behoben

- **Einseitiges Spiel in G-Serie und Astro.** Die handgeschriebenen Dateien
  `10_G_Series_Pipe.xml` und `13_Astro_M42_M48.xml` ließen das Innengewinde in
  den Klassen „gegen echtes Teil“ auf Nennmaß — ein gedruckter Deckel auf einem
  echten Rohr/Adapter hatte null Luft. Beide Dateien kommen jetzt aus Rezepten
  (`recipes/10_…`, `recipes/13_…`) über `tools/build_thread.py`: innen `+δ`,
  außen `−δ`, wie überall sonst. Gefunden und zuerst gefixt von
  [@wolfb63-del](https://github.com/wolfb63-del) in
  [PR #4](https://github.com/grapefruit89/Fusion360-CustomThread/pull/4),
  auf aktuellem `main` aufgearbeitet.
- **M42×1/M48×0,75 hatten nur die halbe ISO-Profiltiefe** (M42 PitchDia
  nominal 41,675 statt 41,350). Jetzt Profilfamilie `iso-metric` (ISO 68-1).
  Die alte Astro-XML war außerdem nicht wohlgeformt (rohes `&` im CustomName).

### Hinzugefügt

- G 1/4, G 3/8, G 1/2 (ISO 228-1) und M42×1 (T2) / M48×0,75 als
  rezeptgeführte Dateien: jetzt **46 Größen in 11 Dateien** in `threads/`.
  Feinsteigungen (1 mm, 0,75 mm, 19 TPI) sind in der README als
  FDM-Warnung dokumentiert.

### Geändert

- PCO 1810 und 28/38/45-400 liegen in `experimental/` (SortOrder 301/302,
  `(exp.)` im Namen), bis Norm oder zwei unabhängige Messungen vorliegen.
  Klean Kanteen Classic als `experimental/303_…` ergänzt.
- README.md/README.de.md, Badge und diese Changelog an den tatsächlichen
  Bestand angepasst (46/11 statt 41/9).

## [1.0.0] — 2026-07-24

Alle bekannten Datenfehler behoben. **Die Gewindemaße haben sich geändert** — bitte den
Abschnitt „Geändert" lesen, bevor du weiterdruckst.

### Behoben

- **Toleranzklassen logen.** `0.15mm (Tight)` hat dem Innengewinde tatsächlich **+0,30 mm**
  zugeschlagen und dem Außengewinde −0,15 mm — in Summe 0,45 mm statt der angekündigten
  0,15 mm. `0.20mm (Safe)` entsprechend 0,60 mm. Die neuen Klassen halten, was ihr Name sagt.
- **`SortOrder` kollidierte mit Autodesk.** Die Werte 1–9 sind von den mitgelieferten
  Standardgewinden belegt (ANSI Unified = 1, ANSI Metric = 2, ISO Metric = 3,
  ISO Trapezoidal = 4 …). Jetzt 201–209, dadurch stehen alle `[3D-Print]`-Einträge sauber
  gruppiert am Ende der Liste.
- **Steigung von PCO 1881** von 2,508 mm auf die belegten **2,7 mm** korrigiert. Eine falsche
  Steigung führt dazu, dass das Gewinde nach wenigen Gängen klemmt, egal wie das Spiel
  eingestellt ist.
- **Datei 08 rechnete anders als alle anderen.** Sie verwendete ±Spielwert, die übrigen acht
  +2×/−1×. Jetzt einheitlich.
- Doppelte Leerzeichen in allen `<CustomName>` entfernt.

### Geändert

- **Sechs Toleranzklassen statt zwei**, aufgeteilt nach der Frage, was gedruckt wird:

  | Klasse | Versatz innen / außen |
  |--------|----------------------:|
  | `0.10 mm - stramm (gegen echtes Teil)` | +0,10 / −0,10 |
  | `0.15 mm - Standard (gegen echtes Teil)` | +0,15 / −0,15 |
  | `0.20 mm - locker (gegen echtes Teil)` | +0,20 / −0,20 |
  | `0.10 mm - stramm (beide gedruckt)` | +0,05 / −0,05 |
  | `0.15 mm - Standard (beide gedruckt)` | +0,075 / −0,075 |
  | `0.20 mm - locker (beide gedruckt)` | +0,10 / −0,10 |

  `0.00mm (Exact)` ist entfallen. Ein Gewinde ohne Spiel lässt sich nicht schrauben — der
  Name versprach das Gegenteil dessen, was passiert.

- **TR8×2-Konflikt aufgelöst.** Beide Varianten bleiben, heißen aber jetzt eindeutig:
  `Trapezoidal 30 deg (ISO)` für gekaufte Gewindestangen, `Trapezoidal 45 deg (FDM)` für
  selbst gedruckte Paare.

> [!IMPORTANT]
> Wer bisher `0.15mm (Tight)` gedruckt hat, findet `0.15 mm - Standard (gegen echtes Teil)`
> **deutlich strammer** — die alte Klasse hatte real dreimal so viel Luft. Falls es klemmt:
> eine Stufe hochgehen.

### Hinzugefügt

- `tools/validate_threads.py` — prüft alle XML-Dateien gegen Struktur- und
  Plausibilitätsregeln (Winkel, Durchmesser, Steigung, Gewindetiefe, Spiel, Profilform,
  eindeutige Namen und SortOrder, verirrte `.txt`-Dateien)
- GitHub Action `validate.yml` — läuft bei jedem Push auf `threads/`
- GitHub Action `release.yml` — baut und hängt die ZIPs automatisch an jeden Tag
- Issue-Vorlagen für Passungsprobleme, neue Gewinde und Fehler
- `CONTRIBUTING.md`
- GitHub Discussions, u. a. eine Sammelstelle für Toleranzwerte je Drucker

### Offen

- Gewinde-Außendurchmesser von PCO 1881: die Dateien rechnen mit 28 mm, Quellen nennen
  ~27,4 mm für das Gewinde (28 mm ist die Bezeichnung des Flaschenhalses). Braucht eine
  Messung am echten Teil — [Issue #3](https://github.com/grapefruit89/Fusion360-CustomThread/issues/3).

## [0.9.0] — 2026-07-24

Erste Veröffentlichung auf GitHub. Überführung der bisherigen ZIP-Sammlung
in ein Repository.

### Hinzugefügt

- 9 Gewindedefinitionen mit insgesamt 41 Größen
- Zweisprachige README (Deutsch / Englisch)
- `docs/konzept.de.md` — Architektur- und Refactoring-Konzept
- `docs/ai-assistant-prompt.de.md` — System-Prompt für KI-gestützte Gewindeerstellung
- `tools/find-threaddata.bat` — findet den ThreadData-Ordner der laufenden Fusion-Instanz
- `examples/CO2-Gewindeschutzkappe.f3d`
- MIT (Code) + CC BY 4.0 (Gewindedaten)

### Behoben

- **Das Trapezgewinde-Paket war eine `.txt`-Datei.** Fusion liest im ThreadData-Ordner
  ausschließlich `*.xml` — die 33 Trapezgrößen von TR8×2 bis TR150×16 wurden also nie
  geladen. Die Endung war ursprünglich Absicht, weil das Quellforum kein XML akzeptiert.
  Im Repo heißt die Datei jetzt korrekt `.xml`.

### Entfernt

- `neu 3.bat` — byte-identische Kopie von `Thread Data Ordner finder.bat`
- `VirusTotal - Home.url` — steht jetzt als Link in der README

[1.0.0]: https://github.com/grapefruit89/Fusion360-CustomThread/compare/v0.9.0...v1.0.0
[0.9.0]: https://github.com/grapefruit89/Fusion360-CustomThread/releases/tag/v0.9.0
