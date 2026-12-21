---
type: pflege-ergebnis
id: 2026-12-20-llm-wiki-als-konzept-aufnehmen
status: umgesetzt
abgeschlossen: 2026-12-21
analyse: "../../01_analyse/output/2026-12-20-llm-wiki-als-konzept-aufnehmen.md"
---
# Pflegeergebnis: LLM-Wiki als Konzept aufnehmen

## Umsetzung

Freigabe: Joachim, 2026-12-21, Revision 1 (Entscheidungsblatt
`../../entscheidungen/2026-12-20-llm-wiki-als-konzept-aufnehmen.md`). Umgesetzt wurde
das freigegebene Delta: Konzept 17 `llm-wiki`, eine Quelle mit Rohauszug, vier Claims,
sechs Beziehungszeilen, Navigationsverweise in 03, 04 und 16, die Route
„Team einführen“ in `CONTEXT.md` und die Zähler dort. Der Pilot wurde nicht verändert.

## Geänderte Dateien

- `concepts/17_llm-wiki.md` – neu, Konzept nach Vorlage (`arbeitsweise`, `aufkommend`, `begrenzt`)
- `sources/llm-wiki.md` – neu, Quellennotiz
- `sources/raw/llm-wiki.md` – neu, Rohauszug aus dem festen Commit `ac46de1`
- `claims/llm-wiki-kernidee.md`, `claims/llm-wiki-schichten.md`,
  `claims/llm-wiki-betrieb.md`, `claims/llm-wiki-grenzen.md` – neu
- `_meta/beziehungen.md` – sechs Zeilen angehängt, sonst unverändert
- `CONTEXT.md` – Zähler 17 Konzepte und 54 Beziehungen, ein Satz in der Route „Team einführen“
- `concepts/03_kontext-kuratierung.md`, `concepts/04_repo-als-gedaechtnis.md`,
  `concepts/16_interpretable-context-methodology.md` – je ein Link auf 17 in der Navigationsliste
- `_tools/index.py` – Darstellungseinträge für `llm-wiki` (Bezeichnung und Position)
- Generierte Dateien neu gebaut: `sources/_index.md`, `claims/_index.md`,
  `concepts/_index.md`, `_meta/graph.jsonl`, `_meta/viz.html`, `_meta/beziehungen.html`,
  `_meta/beziehungen.svg`, `_meta/entscheidungen.md`, `_meta/check.md`
- `pflege/entscheidungen/2026-12-20-llm-wiki-als-konzept-aufnehmen.md` – Status über `start` und `abschluss`

## Ausgeführte Prüfungen

- `python -I _tools/links.py … --graph _meta/graph.jsonl` – 449 Links und Eingaben
  geprüft, **3 defekte Verweise** in `_pilot/…` (dieselben wie im Lauf zu
  Autoresearch, vor diesem Lauf vorhanden, nicht behoben)
- `python -I _tools/viz.py _meta/graph.jsonl -o _meta/viz.html` – 36 Knoten, 109 Kanten
- `python -I _tools/index.py` – Kataloge und Beziehungsdarstellung neu geschrieben
- `python -I _tools/entscheidungen.py pruefen` – PASS, 4 Entscheidungen konsistent
- `python -I _tools/check.py` – PASS: 59 Notizen, 67 Blockzitate, 54 Beziehungen,
  17 Konzeptknoten, 0 Fehler

## Abweichungen und offene Punkte

- **Abrufdatum:** Die Analyse nennt 2026-12-20. Der Rohauszug stammt aus dem festen
  Commit `ac46de1`, den ich am 2026-12-21 abgerufen habe. Ein Abgleich mit dem
  Abruf vom 2026-12-20 ist nicht erfolgt; der Commit ist derselbe. Quellennotiz und
  Rohauszug nennen das Datum 2026-12-21.
- **Position im Graph:** Die Analyse nannte `(1020, 410)`. Dort würde der Knoten
  `autonomiestufen` bei `(1210, 380)` überlappen (horizontaler Abstand 190, Kartenbreite
  192). Gesetzt wurde `(1000, 430)`: kein Überlapp und innerhalb des Clusters.
- **Navigationsverweise:** In 03 und 04 gibt es keinen Abschnitt „Verwandte Konzepte“.
  Der Link auf 17 steht in der letzten Navigationsliste der Notiz, ebenso in 16.
- **Nachkontrolle ausstehend:** Der Vergleich des Diffs mit der freigegebenen Analyse
  durch einen Menschen oder einen getrennten Prüf-Agenten ist noch nicht erfolgt.
- **Keine Aussage über Wirksamkeit:** Konzept 17 und die Claims stellen
  LLM-Wiki als Beschreibung eines Musters dar, nicht als belegte Wirkung.
