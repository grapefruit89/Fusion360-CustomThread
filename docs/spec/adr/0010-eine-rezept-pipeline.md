# ADR-0010 — Eine Rezept-Pipeline: TOML ist die Wahrheit, JSON ist Legacy-Eingabe

**Status:** 📌 vorgeschlagen · **Datum:** 2026-12-25

## Kontext

Es gibt zwei Rezeptwelten: `recipes/*.toml` → `tools/build_thread.py`
(die Pipeline, aus der `threads/` und `experimental/` bitgleich kommen,
per CI-Diff erzwungen) und JSON (`web/index.html`, `src/thread_recipe_parser.py`,
Schema `thread-recipe/1`). FAHRPLAN sagt: eine Pipeline, nicht parallel
weiterwachsen lassen. Issue #6 verlangt die Entscheidung, verbietet aber
das eigenmächtige Löschen der JSON-Welt in demselben Zug — und der
Web-Rechner ist bis zum Plugin der einzige Nicht-Kommandozeilen-Weg
(Verfassung § 4, ADR-0008).

Der Preis der Doppelung ist bereits bezahlt worden: Der Web-Rechner
hatte `intFactor = 0` bei „gegen echtes Teil“ und erzeugte damit frisch
den Einseiten-Bug, den die TOML-Pipeline längst richtig machte.

## Entscheidung

1. **TOML ist die einzige kanonische Rezeptquelle.** Alles Ausgelieferte
   (`threads/`, `experimental/`, später Plugin-Presets) kommt aus
   `*.toml` über `tools/build_thread.py`. Kein neues Gewinde, kein neues
   Rezeptfeld wird in JSON eingeführt.
2. **JSON bleibt als eingefrorene Legacy-Eingabe bestehen**, bis das
   Plugin (FAHRPLAN Phase 2) den Web-Rechner als Endnutzer-Weg ablöst.
   Dann werden `web/index.html` und `src/thread_recipe_parser.py` in
   einem eigenen, angekündigten PR entfernt — nicht still nebenbei.
3. **Eine Formel:** Solange der Web-Rechner existiert, gilt exakt das
   Spielmodell von `build_thread.py`: „gegen echtes Teil“ innen `+δ` /
   außen `−δ`, „beide gedruckt“ je `δ/2`. Abweichung ist ein Bug,
   kein Feature. `tests/test_build_thread.py` prüft die Faktoren im
   Web-Rechner gegen dieses Modell.
4. `src/thread_recipe_parser.py` und seine Tests bleiben, solange der
   Parser existiert — ungetesteter Legacy-Code wäre schlechter als
   getesteter. Mit der Entfernung in Punkt 2 gehen sie gemeinsam.

## Konsequenzen

**Gut:** keine zweite Wahrheit mehr, kein stiller Bruch für Leute, die
den Web-Rechner verlinkt haben, Entfernungszeitpunkt an ein echtes
Ereignis (Plugin) gebunden statt an einen Kalender.

**Schlecht:** Bis zum Plugin bleibt doppelte Rechenlogik im Baum und
muss bei Formeländerungen an zwei Stellen angefasst werden. Genau
dafür gibt es den Paritätstest in Punkt 3.
