<div align="center">

# 🔩 Fusion360-CustomThread

**Gewindeprofile für den FDM-Druck in Autodesk Fusion — kein Sweep, kein verdrehtes Profil.**

[![Validate](https://github.com/grapefruit89/Fusion360-CustomThread/actions/workflows/validate.yml/badge.svg)](https://github.com/grapefruit89/Fusion360-CustomThread/actions/workflows/validate.yml)
[![Discussions](https://img.shields.io/github/discussions/grapefruit89/Fusion360-CustomThread)](https://github.com/grapefruit89/Fusion360-CustomThread/discussions)
[![License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/Gewindedaten-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Plattform-Windows%20%7C%20macOS-informational)](#installation)
[![Fusion](https://img.shields.io/badge/Autodesk-Fusion-orange)](https://www.autodesk.com/products/fusion-360/)
[![Threads](https://img.shields.io/badge/Gewinde-46%20Gr%C3%B6%C3%9Fen-success)](#-inhalt-des-pakets)

[English](README.md) · **Deutsch**

</div>

---

> [!CAUTION]
> Diese Gewinde sind für **Schutzkappen, Deko und unbelastete mechanische Spielereien**.
> Niemals für druckführende Teile (CO₂, PET, Sodastream), stromführende Fassungen (E27)
> oder tragende Verschraubungen. Bitte vor dem Drucken [Sicherheit](#-sicherheit) lesen.

---

## Inhalt

- [Warum es das gibt](#warum-es-das-gibt)
- [Inhalt des Pakets](#-inhalt-des-pakets)
- [Installation](#installation)
- [Toleranzklassen](#toleranzklassen)
- [Das Update-Problem](#das-update-problem)
- [Eigene Gewinde bauen](#eigene-gewinde-bauen)
- [Wie so eine Gewinde-XML funktioniert](#wie-so-eine-gewinde-xml-funktioniert)
- [Community](#-community)
- [Roadmap](#roadmap)
- [Sicherheit](#-sicherheit)
- [Herkunft & Lizenz](#herkunft--lizenz)

---

## Warum es das gibt

Zwei Probleme, eine Lösung.

**Problem 1 — Fusions Standardgewinde sind aus Metall gedacht.** Sie setzen Fräse und
Gewindebohrer voraus. Druckt man sie in PLA, klemmen sie: Kunststoff dehnt sich beim
Drucken aus, die Düse verrundet jede scharfe Spitze, und die erste Schicht quillt nach
außen. Was in Stahl passt, sitzt in Plastik fest.

**Problem 2 — ein Gewinde von Hand zu modellieren ist eine Qual.** Der übliche Rat lautet
*Profil zeichnen, Spirale anlegen, Erhebung entlang Pfad*. Wer es probiert hat, kennt das
Ergebnis: Das Profil verdreht sich unterwegs und das Teil ist unbrauchbar.[^forum]

Dieses Projekt umgeht beides. Das Gewinde wird **mathematisch korrekt von Fusions eigenem
Gewinde-Werkzeug** aus einer Definitionsdatei erzeugt — kein Zeichnen, kein Sweep, kein
Verdrehen. Und die Zahlen in dieser Datei berücksichtigen bereits, wie sich FDM verhält.

> [!NOTE]
> Hier ist kein Plugin und keine ausführbare Datei drin. Das sind schlichte XML-Textdateien,
> die Fusion beim Start einliest. Du kannst jede einzelne im Editor öffnen und nachlesen,
> was sie tut.

---

## 📦 Inhalt des Pakets

46 Gewindegrößen in 11 Dateien, alle im Fusion-Dropdown mit `[3D-Print]` vorangestellt:

| # | Datei | Gewinde | Ø | Steigung | Winkel | Wofür |
|:-:|-------|---------|--:|---------:|-------:|-------|
| 1 | [`01_TR21x4_Sodastream.xml`](threads/01_TR21x4_Sodastream.xml) | TR21×4 | 21 mm | 4 mm | 30° | Sodastream-Zylinder |
| 2 | [`02_DIN477_CO2.xml`](threads/02_DIN477_CO2.xml) | W 21,8 × 1/14" | 21,8 mm | 14 TPI | 55° | CO₂- / Gasflaschen (DIN 477) |
| 3 | [`03_PCO1881_PET.xml`](threads/03_PCO1881_PET.xml) | PCO 1881 | 28 mm[^dia] | 2,7 mm | 60° | PET-Getränkeflaschen |
| 4 | [`04_G34_Gardena.xml`](threads/04_G34_Gardena.xml) | G 3/4" | 26,441 mm | 14 TPI | 55° | Gartenschlauch, Wasserhahn, Gardena |
| 5 | [`05_UNC_1-4_Tripod.xml`](threads/05_UNC_1-4_Tripod.xml) | 1/4"-20 UNC | 6,35 mm | 20 TPI | 60° | Kamera- / Fotostativ |
| 6 | [`06_UNC_3-8_Tripod.xml`](threads/06_UNC_3-8_Tripod.xml) | 3/8"-16 UNC | 9,525 mm | 16 TPI | 60° | Profi-Stativ |
| 7 | [`07_E27_LampSocket.xml`](threads/07_E27_LampSocket.xml) | E27 | 27 mm | 3,629 mm | 60° | Lampenfassung (nur Deko!) |
| 8 | [`08_Trapezoidal_FDM_TR8-TR150.xml`](threads/08_Trapezoidal_FDM_TR8-TR150.xml) | **TR8×2 → TR150×16** | 8–150 mm | 2–16 mm | **45°** | 33 Größen. Spindeln, Klemmen, große Deckel |
| 9 | [`09_TR8x2_ISO30.xml`](threads/09_TR8x2_ISO30.xml) | TR8×2 | 8 mm | 2 mm | 30° | Normgerechtes Trapezgewinde[^tr8] |
| 10 | [`10_G_Series_Pipe.xml`](threads/10_G_Series_Pipe.xml) | G 1/4, G 3/8, G 1/2 | 13,157–20,955 mm | 19/19/14 TPI | 55° | Rohrgewinde (ISO 228-1) |
| 13 | [`13_Astro_M42_M48.xml`](threads/13_Astro_M42_M48.xml) | M42×1 (T2), M48×0,75 | 42 / 48 mm | 1 / 0,75 mm | 60° | Astro- / Fotoadapter |

Dateien 11 und 12 (PCO 1810, 28/38/45-400) liegen in [`experimental/`](experimental/) —
ihre Maße sind noch nicht durch Norm oder zwei unabhängige Messungen belegt und
zählen deshalb nicht zu den 46 Größen oben.

> [!WARNING]
> **Feine Steigungen drucken schlecht.** M42×1, M48×0,75 und die G-Gewinde mit
> 19 TPI (1,337 mm Steigung) liegen unter den ~1,5 mm, ab denen FDM das Profil
> verschmiert. Der Validator warnt zu Recht. Testdruck einplanen, eher eine
> lockerere Klasse wählen und mit Fehlversuchen rechnen — die Zahlen stimmen,
> der Drucker ist die Grenze.

Dazu:

- 📐 [`examples/CO2-Gewindeschutzkappe.f3d`](examples/) — eine fertige Schutzkappe zum Anschauen
- 🔍 [`tools/find-threaddata.bat`](tools/) — findet den ThreadData-Ordner der *laufenden* Fusion-Instanz
- 🤖 [`docs/ai-assistant-prompt.de.md`](docs/) — Prompt, der jeden Chatbot zum Gewinde-Generator macht
- 📚 [`legacy/`](legacy/) — die ursprüngliche Forum-Fassung samt Umbenennungs-Tabelle
- 📐 [`docs/profilgeometrie.de.md`](docs/profilgeometrie.de.md) — wie Fusion aus fünf Zahlen ein Profil macht, mit Gegenprobe an den Normwerten
- 🔗 [`docs/QUELLEN.md`](docs/QUELLEN.md) — **alle Quellen an einer Stelle**: Projekte, Werkzeuge, Normen, Fundstellen und die sieben wiederkehrenden Fehlermuster mit Beleg und Gegenmaßnahme

> [!TIP]
> Datei **#8** ist die interessanteste. 33 Trapezgrößen mit **45° Flankenwinkel** — flachere
> Flanken drucken sich ohne Stützen und schälen beim Überhang nicht ab. Autodesk selbst
> verwendet 45° für seine *Inch Tapping Threads for Plastics*. Das ist also keine Bastelei,
> sondern dieselbe Überlegung, auf mehr Größen angewendet.

---

## Installation

Fusion lädt Gewindedefinitionen aus einem Ordner **innerhalb seines eigenen
Versionsverzeichnisses**. Einen benutzereigenen Ablageort dafür gibt es nicht.

<details open>
<summary><b>🪟 Windows</b></summary>

1. **Fusion starten** und laufen lassen.
2. **`tools/find-threaddata.bat`** doppelklicken.
   Das Tool findet den Ordner der *laufenden* Instanz und öffnet ihn im Explorer.
3. Alles aus **`threads/`** in dieses Fenster kopieren.
4. **Fusion komplett schließen und neu starten.**
5. <kbd>ERSTELLEN</kbd> → <kbd>Gewinde</kbd> → Haken bei **Modelliert** → dein Gewinde unter **Typ** wählen.

Lieber von Hand? Das hier in die Explorer-Adressleiste einfügen:

```text
%LOCALAPPDATA%\Autodesk\webdeploy\production
```

Dann den zuletzt geänderten Ordner öffnen und weiter nach
`Fusion\Server\Fusion\Configuration\ThreadData`.

</details>

<details>
<summary><b>🍎 macOS</b></summary>

Die `.bat` ist Windows-only. Im Finder <kbd>⌘</kbd><kbd>⇧</kbd><kbd>G</kbd> drücken und
eingeben:

```text
~/Library/Application Support/Autodesk/webdeploy/production
```

Den neuesten Versionsordner öffnen, dann weiter nach
`Autodesk Fusion.app/Contents/Libraries/Applications/Fusion/Fusion/Server/Fusion/Configuration/ThreadData`.

Dateien aus `threads/` dorthin kopieren, Fusion neu starten.

</details>

<details>
<summary><b>🛡️ Update-fest: ThreadKeeper benutzen</b></summary>

[ThreadKeeper](https://github.com/thomasa88/ThreadKeeper) von Thomas Axelsson ist ein
kostenloses Fusion-Add-in (MIT), das Gewindedefinitionen **nach jedem Fusion-Update
automatisch wiederherstellt**. Es bringt selbst keine Gewinde mit — dafür gibt es dieses
Projekt.

1. ThreadKeeper installieren — **bevorzugt von [GitHub Releases](https://github.com/thomasa88/ThreadKeeper/releases)**, nicht aus dem Autodesk App Store.
2. *UTILITIES → THREADKEEPER → Open ThreadKeeper directory*
3. Inhalt von `threads/` dort ablegen.
4. Fertig. Bei jedem Fusion-Start werden sie neu eingespielt.

> [!TIP]
> **Warum GitHub statt App Store:** Autodesks Freigabe dauert Wochen. Anfang 2025 war die
> App-Store-Fassung über einen Monat lang defekt (Fehlerdialog beim Start), während auf
> GitHub längst der Fix lag. Wenn ThreadKeeper bei dir einen Python-Fehler wirft, hol dir
> zuerst die aktuelle GitHub-Version — die App-Store-Version muss dafür deinstalliert werden.

</details>

> [!IMPORTANT]
> Die Gewinde erscheinen erst nach einem **kompletten Neustart** von Fusion. Kein Neuladen,
> kein neues Dokument — Programm beenden und neu starten.

---

## Toleranzklassen

Jede Datei bringt **sechs Passungen** mit. Auswahl in Fusion unter **Klasse** — es muss
nichts bearbeitet werden.

Zuerst die Frage, die alles entscheidet: **Ist das Gegenstück echt, oder druckst du beide
Teile?**

| Klasse | Versatz innen / außen | Ergibt |
|--------|----------------------:|--------|
| `0.10 mm - stramm (gegen echtes Teil)` | +0,10 / −0,10 | 0,10 mm gegen das echte Teil |
| `0.15 mm - Standard (gegen echtes Teil)` | +0,15 / −0,15 | 0,15 mm gegen das echte Teil ← **Voreinstellung** |
| `0.20 mm - locker (gegen echtes Teil)` | +0,20 / −0,20 | 0,20 mm gegen das echte Teil |
| `0.10 mm - stramm (beide gedruckt)` | +0,05 / −0,05 | 0,10 mm zwischen deinen zwei Teilen |
| `0.15 mm - Standard (beide gedruckt)` | +0,075 / −0,075 | 0,15 mm zwischen deinen zwei Teilen |
| `0.20 mm - locker (beide gedruckt)` | +0,10 / −0,10 | 0,20 mm zwischen deinen zwei Teilen |

**Warum es nur zwei Fälle sind und nicht drei:** Wenn das Gegenstück echt ist, druckst du
entweder den Deckel *oder* den Bolzen — Fusion benutzt dann sowieso nur die Hälfte der
Klasse, die zu deinem Bauteil gehört. Ob „Deckel gedruckt" oder „Bolzen gedruckt" spielt für
die Zahlen also keine Rolle. Nur wenn **beide** Teile aus dem Drucker kommen, addieren sich
die Abweichungen — dann bekommt jede Seite die Hälfte.

> [!IMPORTANT]
> **Verhaltensänderung gegenüber v0.9.0.** Die alten Klassen haben dem Innengewinde das
> *Doppelte* des genannten Werts zugeschlagen (`0.15mm (Tight)` bedeutete real +0,30 mm) und
> dem Außengewinde den einfachen — in Summe 0,45 mm statt 0,15 mm. Die neuen Klassen halten,
> was ihr Name sagt. Wer bisher „Tight" gedruckt hat, findet `0.15 Standard` deutlich
> strammer. Falls es klemmt: **eine Stufe hochgehen.**

Zur Einordnung: Ein ganz normales **M20×2,5 in 6H/6g** — die Schraube aus dem Baumarkt —
hat am Flankendurchmesser zwischen 0,042 mm und rund 0,42 mm Luft, typisch etwa 0,2 mm.
0,15 mm liegt damit **in derselben Größenordnung wie eine serienmäßige
Metallverschraubung**, eher am strammen Ende.

> [!NOTE]
> **Warum hier nirgends „H7" steht.** ISO-286-Toleranzen wie H7 beschreiben *glatte* Maße —
> Bohrungen und Wellen. Für Gewinde gilt eine andere Norm, ISO 965 mit Klassen wie 6H/6g.
> Die beiden Systeme lassen sich nicht ineinander umrechnen. Und H7 wären bei Ø 28 mm
> gerade 0,021 mm — das hält kein FDM-Drucker, und für ein Gewinde bräuchte es das auch nicht.

Was dich wirklich begrenzt, ist das Verfahren, nicht eine Norm:

- eine 0,4er Düse **kann** keine scharfe Gewindespitze legen — die Flanken werden verrundet
- bei 0,2 mm Schicht und 2,7 mm Steigung ist eine Flanke eine **13-stufige Treppe**, keine Gerade
- Elefantenfuß drückt die ersten Schichten nach außen
- Schwund: PETG und ABS brauchen spürbar mehr Spiel als PLA
- **Orientierung zählt** — liegend gedruckt braucht mehr Spiel als stehend

**Erst einen kurzen Testring drucken.** Acht Millimeter Gewinde sagen dir in 20 Minuten
mehr als jede Tabelle.

---

## Das Update-Problem

Jedes Fusion-Update installiert in einen **neuen Ordner mit neuem Hash** — und die
Gewindedefinitionen wandern nicht mit:

```mermaid
flowchart LR
    A["Fusion 2.0.1234<br/>production/<b>a1b2c3…</b>"] -->|"✅ hier liegen deine Gewinde"| B["ThreadData/"]
    A -.->|"Update"| C["Fusion 2.0.5678<br/>production/<b>d4e5f6…</b>"]
    C -->|"❌ leer"| D["ThreadData/"]
    B -.->|"verwaist,<br/>wird nie wieder gelesen"| D
```

Deine Dateien sind nicht gelöscht — sie liegen noch im alten Ordner, den Fusion nur nicht
mehr liest.

Drei Wege damit umzugehen:

- [x] **Manuell** — `find-threaddata.bat` nochmal laufen lassen und neu kopieren. Geht immer.
- [x] **ThreadKeeper** — ein fremdes Add-in erledigt es bei jedem Start ([oben](#installation))
- [ ] **Eigenes Add-in** — geplant, siehe [Roadmap](#roadmap)

---

## Eigene Gewinde bauen

Fusions Gewinde-Maschinerie ist begrenzter, als sie aussieht — und genau diese Grenzen zu
kennen, macht eigene Gewinde einfach.

### Was geht und was nicht

| ✅ Möglich | ❌ Unmöglich |
|-----------|-------------|
| Jeder Flankenwinkel (spitz → fast flach) | **Asymmetrische Profile** — Sägezahn / Buttress |
| Jede Steigung | **Echte Rundprofile** (echtes E27, Rd-Gewinde) |
| Jede Gewindetiefe | Unterschiedliche Kopf- und Fußverrundung |
| Jeder Durchmesser, jedes Spiel | Variable Steigung |
| Spitz, Trapez, fast rechteckig | Mehrgängig & Linksgewinde<sup>*</sup> |

<sup>*</sup> <sub>Mehrgängig und Linksgewinde gibt es sehr wohl — die stellst du im Fusion-Dialog ein, nicht in der XML.</sub>

Es gibt genau **einen** `<Angle>`, und der gilt für *beide* Flanken. Diese eine Tatsache
erklärt jeden Eintrag in der rechten Spalte. Du willst ein echtes Sägezahngewinde? Dann
zurück zu Spirale + Sweep.

### Es gibt nur 5 Grundformen

Fusion liefert 18 Definitionsdateien mit — die verteilen sich auf fünf Flankenwinkel:

| Winkel | Standarddateien | Guter Ausgangspunkt für |
|-------:|-----------------|-------------------------|
| **60°** | ISO Metric, ANSI Metric M, ANSI Unified, GB Metric, Inch Tapping, Metric Forming, AFBMA Locknuts, DIN Wood Screw, GOST Self-tapping | Alltags-Spitzgewinde |
| **55°** | ISO / BSP / DIN / JIS / GB Pipe Threads | Whitworth-Familie, Rohr, Schlauch |
| **45°** | Inch Tapping Threads **for Plastics** | 🖨️ FDM-freundlich |
| **30°** | ISO Metric Trapezoidal, Metric Tapping Threads **for Plastics** | Bewegungsgewinde, Deckel |
| **29°** | ACME Screw Threads | Zoll-Trapez |

### 🤖 Die Rechnerei einem Chatbot überlassen

In [`docs/ai-assistant-prompt.de.md`](docs/ai-assistant-prompt.de.md) liegt ein
vollständiger System-Prompt. Rein in ChatGPT, Claude oder Gemini, und du beschreibst
einfach, was du drucken willst:

> **Du:** Hey ich will einen Deckel für eine Wasserflasche drucken, was ist das für ein Gewinde?
>
> **Assistent:** Das ist mit hoher Wahrscheinlichkeit ein PCO 1881 — der Standard bei
> praktisch allen PET-Einwegflaschen seit etwa 2010. 28 mm Außendurchmesser, 60°
> Spitzprofil. Eine Frage vorweg: Druckst du nur den Deckel und schraubst ihn auf eine
> echte Flasche — oder druckst du auch den Flaschenhals selbst?

Diese Frage ist kein Smalltalk. Sie entscheidet, **wo das Spiel hinkommt**:

| Fall | Du druckst | Spiel kommt auf |
|:----:|------------|-----------------|
| **A** | nur den Deckel, Flasche ist echt | nur `internal` — `external` muss exakt auf Nennmaß bleiben, sonst passt die echte Flasche nicht |
| **B** | nur den Bolzen, Gegenstück ist echt | nur `external` |
| **C** | beide Teile | halbes Spiel auf jede Seite |

> [!NOTE]
> Eine fehlerhafte XML lässt nicht nur das eigene Gewinde verschwinden — sie kann **Fusions
> komplette Gewindeliste abschießen**, Standardgewinde inklusive. Immer eine Kopie behalten
> und KI-Output prüfen, bevor er in den Ordner wandert.

---

## Wie so eine Gewinde-XML funktioniert

<details>
<summary><b>Aufklappen — Feld für Feld</b></summary>

Die Datei enthält **keine Form**. Sie enthält Zahlen. Fusion zeichnet daraus immer dieselbe
Grundform: ein symmetrisches, oben und unten gekapptes V.

```
     MajorDia/2  ─────┬───────┐   ← Kappung oben
                      │  ╱ ╲  │
     PitchDia/2  ─────│ ╱   ╲ │   ← Angle = Öffnungswinkel (voll)
                      │╱     ╲│
     MinorDia/2  ─────┴───────┘   ← Kappung unten
                      │←Pitch→│
```

Die theoretische Profilhöhe folgt aus Winkel und Steigung:

$$H = \frac{P}{2 \cdot \tan(A/2)}$$

…und wie viel von diesem `V` stehen bleibt, bestimmt die Differenz aus `MajorDia` und
`MinorDia`. Genau deshalb **ist** ein stark gekapptes 30°-V ein Trapezgewinde.

| Element | Bedeutung | Wirkung beim Druck |
|---------|-----------|--------------------|
| `<Angle>` | voller Flankenöffnungswinkel | 60° metrisch/UNC · 55° Whitworth · 30° ISO-Trapez · **45° FDM** |
| `<Pitch>` / `<TPI>` | mm pro Gang / Gänge pro Zoll | unter ~1,5 mm verschmiert FDM das Profil |
| `<MajorDia>` | Außendurchmesser | bei `internal` größer, bei `external` kleiner → das ist das Spiel |
| `<PitchDia>` | Flankendurchmesser | trägt die eigentliche Kraft |
| `<MinorDia>` | Kerndurchmesser | |
| `<TapDrill>` | Bohrerdurchmesser | nur bei `internal`, für Fusions Bohrungswerkzeug |
| `<Class>` | freier Text | hier zweckentfremdet als **Spiel-Wähler** |
| `<Gender>` | `internal` / `external` | beide je Klasse nötig |
| `<SortOrder>` | Position im Dropdown | Autodesk belegt 1–63 |
| `<ExternalOnly>` | blendet Innengewinde aus | für Gewinde, die es nur als Bolzen gibt |

Harte Regel: `MajorDia > PitchDia > MinorDia`. Wer das verletzt, stülpt das Profil nach innen.

**Ein Trapezgewinde ist nichts anderes als ein Spitzgewinde ohne Spitzen.** Die
„verschiedenen Gewindearten" in Fusion sind kein Formenkatalog, sondern verschiedene Zahlen
in derselben Formel. Nachgerechnet an unseren eigenen Dateien: die Kopf- und Fußfasen landen
exakt auf 0,366·P (ISO-Trapez), P/8 und P/4 (ISO metrisch) bzw. P/6 (Whitworth) — siehe
[`docs/profilgeometrie.de.md`](docs/profilgeometrie.de.md). Prüfen kannst du das selbst mit
`python tools/show_profile.py threads/01_TR21x4_Sodastream.xml`.

</details>

---

## 💬 Community

Fragen, Druckergebnisse und Erfahrungswerte gehören in die
**[Discussions](../../discussions)** — dort geht nichts unter und andere finden es wieder.

| Kategorie | Wofür |
|-----------|-------|
| [📏 Toleranzen](../../discussions/1) | **Der wichtigste Thread.** Welche Klasse passt auf deinem Drucker mit deinem Material? Genau das lässt sich nicht ausrechnen, nur sammeln. |
| [❓ Q&A](../../discussions/categories/q-a) | „Welche Klasse nehme ich für …?", „Wie messe ich das aus?" |
| [🖨️ Show and tell](../../discussions/categories/show-and-tell) | Zeig, was du damit gebaut hast. Fotos willkommen. |
| [💡 Ideen](../../discussions/categories/ideas) | Vorschläge fürs Projekt |

Etwas ist **kaputt** oder ein Gewinde **passt nicht**? Dann bitte ein
[Issue](../../issues/new/choose) — die Vorlagen fragen genau die Werte ab, die es
reproduzierbar machen. Wie du beim Mitmachen am meisten hilfst, steht in
[CONTRIBUTING.md](CONTRIBUTING.md).

---

## Roadmap

**v1.0 — die Daten in Ordnung bringen** ✅ *erledigt*

- [x] `SortOrder` auf 201–209 (kollidierte mit Autodesks 1–63)
- [x] Toleranzklassen vereinheitlicht → sechs Klassen, zwei Fälle × drei Spielwerte
- [x] Spiel sauber nach Fall aufgeteilt (Gegenstück echt / beide gedruckt)
- [x] TR8×2-Konflikt aufgelöst — beide bleiben, aber eindeutig benannt[^tr8]
- [x] Steigung von PCO 1881 korrigiert: 2,508 mm → **2,7 mm**
- [x] CI-Validierung aller XML-Dateien bei jedem Push
- [ ] Gewindedurchmesser von PCO 1881 nachmessen ([Issue #3](../../issues/3))

**v2.0 — das Add-in**

- [ ] Gewinde beim Fusion-Start wiederherstellen (update-fest)
- [ ] Menü: Status, Force-Sync, Bibliothek öffnen
- [ ] **Einfüge-Box**: KI-generierte XML einfügen, prüfen lassen, speichern
- [ ] Knopf „Prompt für KI kopieren" — schließt den Kreis

**v2.1 — Kür**

- [ ] Druckbares Kalibrier-Testteil für die Toleranzen
- [ ] Grafische Profil-Vorschau

---

## ⚠️ Sicherheit

> [!CAUTION]
> **Die Verwendung erfolgt ausdrücklich auf eigene Gefahr. Bitte schalte deinen gesunden
> Menschenverstand ein.**
>
> 1. **Keine technischen Verschraubungen.** Diese Gewinde sind für Schutzkappen,
>    Staubschutz und unbelastete mechanische Spielereien. Nichts, was halten muss.
> 2. **Gefahr durch Druck.** Gewinde für PET-Flaschen, Sodastream oder Gasflaschen (CO₂)
>    stehen im Original unter erheblichem Druck. Ein gedrucktes Kunststoffteil hält dem
>    **nicht** stand. Berstende Teile verursachen schwere Augen- und Gesichtsverletzungen.
>    Niemals für druckführende Bauteile.
> 3. **Lebensgefahr durch Strom.** Das E27-Gewinde darf niemals für echte stromführende
>    Fassungen verwendet werden. Stromschlag- und Brandgefahr — PLA und PETG erweichen bei
>    Lampenwärme.
> 4. **Nicht lebensmittelecht.** In den Schichtrillen setzen sich Bakterien fest, die sich
>    nicht auswaschen lassen.
> 5. **Keine Haftung.** Ich habe diese Dateien nach bestem Wissen erstellt, bin jedoch nicht
>    allmächtig. Keinerlei Haftung für Schäden an Hardware, Material oder Personen.
>
> Wer sich unsicher ist: die Dateien bitte **nicht** für sicherheitsrelevante Anwendungen
> nutzen.

Sicherheitsbewusst? Jede Datei hier ist Klartext — lies sie. Und prüfen darfst du das Ganze
gern bei [VirusTotal](https://www.virustotal.com/gui/home/upload).

---

## Herkunft & Lizenz

Entstanden unter intensiver Zuhilfenahme von KI, um die Brücke zwischen klassischer Mechanik
und 3D-Druck zu schlagen. Der Weg war: analysieren, welche Gewinde in Fusion für den Alltag
fehlen → Autodesks originale `ThreadData`-Dateien als Basis auswerten → die Profile so
umrechnen, dass die materialbedingte Ausdehnung beim FDM-Druck (0,15 mm / 0,20 mm) direkt
im Gewindegang steckt.

- **Code und Werkzeuge** — MIT
- **Gewindedefinitionen** — CC BY 4.0
- [@wolfb63-del](https://github.com/wolfb63-del) — hat den einseitigen
  Spiel-Fehler in den handgeschriebenen G-Serie-/Astro-Dateien gefunden und in
  [PR #4](https://github.com/grapefruit89/Fusion360-CustomThread/pull/4) gefixt;
  auf aktuellem `main` mit Credit aufgearbeitet.
- Verwandt: [ThreadKeeper](https://github.com/thomasa88/ThreadKeeper) ·
  [CustomThreads](https://github.com/BalzGuenat/CustomThreads) ·
  [Fusion-360-FDM-threads](https://github.com/DurbansPoison/Fusion-360-FDM-threads)

Falsche Zahl gefunden? [Issue aufmachen](../../issues) — gemessene Werte sind besonders
willkommen.

<div align="center">

**Viel Erfolg beim sicheren Konstruieren.** 🖨️

</div>

[^forum]: Das Verdreh-Problem beim Sweep wird hier ausführlich diskutiert:
    [forum.drucktipps3d.de](https://forum.drucktipps3d.de/forum/thread/45313-erhebung-entlang-pfad-verdreht-profil/)

[^dia]: „28 mm" ist die Bezeichnung des *Flaschenhalses*, nicht der Gewindedurchmesser.
    Quellen geben den Gewinde-Außendurchmesser mit ~27,4 mm an. Die Dateien rechnen bisher
    mit 28 mm — offen als [Issue #3](../../issues/3). Die Steigung wurde in v1.0.0 von
    2,508 mm auf die belegten **2,7 mm** korrigiert.

[^tr8]: TR8×2 gibt es hier zweimal: normgerecht mit 30° (diese Datei) und druckfreundlich
    mit 45° in Datei #8. Wenn du auf eine gekaufte Trapez-Gewindestange schraubst, nimm die
    30°-Variante. Wenn du beide Teile selbst druckst, nimm 45°.
