---
type: pflege-ergebnis
id: 2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen
status: blockiert
abgeschlossen: 2026-12-21
analyse: "../../01_analyse/output/2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen.md"
---
# Pflegeergebnis: Skills-as-Folders mit Sekundärquelle aufnehmen

## Umsetzung

Freigegeben von Joachim für Revision 1 am 2026-12-21. Die Stufe 02 hat das Delta
umgesetzt, die Prüfungen laufen grün (`check.py` pass, `pruefen` konsistent).
Die automatische Nachkontrolle hat den Vorgang trotzdem blockiert. Sie meldet
Änderungen außerhalb des Deltas. Die Ursachen sind unten aufgelistet.

Umgesetzt wurden:

- Vier Quellennotizen (`agentskills-spezifikation`, `agentskills-client-implementation`,
  `claude-code-skills`, `skills-as-folders`) mit vier Rohauszügen.
- Vier Claims (`skills-als-ordner`, `skills-laden-stufen`, `skills-pfade`, `skills-zero-boilerplate`).
- Konzept 18 `skills-as-folders`.
- Navigationslinks in Konzept 09 und 16.
- Vier Zeilen im Beziehungsregister.

## Geänderte Dateien

- `sources/agentskills-spezifikation.md`, `sources/raw/agentskills-spezifikation.md` – neu
- `sources/agentskills-client-implementation.md`, `sources/raw/agentskills-client-implementation.md` – neu
- `sources/claude-code-skills.md`, `sources/raw/claude-code-skills.md` – neu
- `sources/skills-as-folders.md`, `sources/raw/skills-as-folders.md` – neu
- `claims/skills-als-ordner.md`, `claims/skills-laden-stufen.md`, `claims/skills-pfade.md`, `claims/skills-zero-boilerplate.md` – neu
- `concepts/18_skills-as-folders.md` – neu
- `concepts/09_deterministische-leitplanken.md`, `concepts/16_interpretable-context-methodology.md` – Navigationslink
- `_meta/beziehungen.md` – vier Zeilen
- `_tools/index.py` – Knotenposition und Beschriftung für Konzept 18 ergänzt
- Erzeugt: Kataloge, `_meta/graph.jsonl`, `_meta/viz.html`, `_meta/beziehungen.html/.svg`, `_meta/check.md`, `_meta/entscheidungen.md`

## Ausgeführte Prüfungen

- `python -I _tools/links.py …` – 58 Dateien, 456 Links, 0 defekt
- `python -I _tools/viz.py …` – 37 Knoten, 115 Kanten
- `python -I _tools/index.py` – nach Ergänzung von `_tools/index.py` ohne Fehler
- `python -I _tools/entscheidungen.py pruefen` – 12 Entscheidungen konsistent
- `python -I _tools/check.py` – pass; 79 Notizen, 87 Blockzitate, 58 Beziehungen, 18 Konzeptknoten, 0 Fehler
- `python -I _tools/entscheidungen.py nachkontrolle …` – blockiert (siehe unten)

## Abweichungen und offene Punkte

1. **Nachkontrolle blockiert, Ursache im Vorschlag:** Die Analyse hat das Delta in Abschnitt 5 statt Abschnitt 4 gelegt. Die Nachkontrolle liest aber nur den Abschnitt „## 4.“. Deshalb galt jede Änderung als außerhalb des Deltas. Die Analyse nachträglich umzunummerieren würde ihren Hash ändern und die Freigabe ungültig machen.
2. **`_tools/index.py` geändert:** Die Visualisierung kannte Konzept 18 nicht und brach ab. Ich habe Beschriftung und Position ergänzt. Das ist keine Wissensänderung, war aber nicht im Delta.
3. **Beleglage eines Claims geändert:** `skills-als-ordner` steht im Delta mit `beleglage: mittel`. Die Schemadefinition verlangt dafür Studien oder mehrere unabhängige Praxisberichte. Ein einzelner Standardtext erfüllt das nicht. Umgesetzt mit `begrenzt`.
4. **Quellenstatus nach zweitem Abruf:** Die drei Primärquellen sind `geprueft`, weil sechs, vier und fünf Fragmente des Rohauszugs im zweiten Abruf wörtlich gefunden wurden. Der HTML-Quelltext wurde nicht geprüft. Der Rohauszug von `claude-code-skills` stammt nur aus dem gelesenen Teil der Seite (etwa 40 % abgeschnitten).
5. **Datumsfelder:** Die vier Quellen tragen `datum: unbekannt`, weil die Seiten kein Datum ausweisen. `check.py` hat das akzeptiert.

Der Vorgang bleibt `blockiert`. Um ihn abzuschließen, braucht es eine neue Revision mit korrigierter Analyse (Abschnittsnummern, Beleglage, index.py-Änderung als Delta) und eine neue Freigabe.
