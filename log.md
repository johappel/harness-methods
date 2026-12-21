# Pflege-Log

Chronologisches Protokoll abgeschlossener Pflegefälle. Einträge werden von
[02_anwenden](pflege/02_anwenden/CONTEXT.md) angehängt; die Prüfung steht im
jeweiligen Vorgang und in [_meta/check.md](_meta/check.md).

## 2026-12-20 — 2026-12-20-agenten-schwaerme-mehr-agenten-nur-fuer-unabhaen

- **Änderung:** Neues Konzept „15 Agenten-Schwärme – Mehr Agenten nur für
  unabhängige Arbeit“ mit neuer Quelle `anthropic-multiagent`, acht Claims,
  fünf typisierten Beziehungen und Routenverweisen; `_tools/index.py` um zwei
  Darstellungseinträge für den neuen Knoten ergänzt (Nachtrag vom getrennten
  Prüf-Agenten freigegeben); `CONTEXT.md` nennt 43 Beziehungen, und beide
  Vorschaubilder (`_meta/beziehungen-vorschau.png`, `_meta/viz-vorschau.png`)
  wurden aus den neu gebauten HTML-Dateien neu erzeugt (weiterer Nachtrag).
- **Dateien:** `concepts/15_agenten-schwaerme.md`, `sources/anthropic-multiagent.md`,
  `sources/raw/anthropic-multiagent.md`, die acht Claims in `claims/`, Register,
  `CONTEXT.md`, Konzepte 03 und 14, `_tools/index.py`, neu gebaute Kataloge und
  Visualisierungen.
- **Prüfung:** `python -I _tools/check.py` – PASS: 44 veröffentlichte Notizen,
  40 Blockzitate, 43 typisierte Beziehungen, 15 Konzeptknoten, 0 Fehler.
- **Freigabe:** getrennter Prüf-Agent `pruefer`, 2026-12-20; zwei Auflagen
  erfüllt (achter Claim `schwarm-eval`; Wortlautpräzisierungen).
- **Nachkontrolle:** erste Runde FAIL wegen zweier Altstände (Zahl 38 in
  `CONTEXT.md`, veraltete Vorschaubilder); drei freigegebene Korrekturen
  umgesetzt; abschließende Runde **PASS** durch `pruefer`, 2026-12-20.

## 2026-12-20 — 2026-12-20-icm-als-eigenes-konzept

- **Änderung:** Neues Konzept „16 Interpretable Context Methodology (ICM) –
  Ordnerstruktur als Orchestrierung“ mit neuer Quelle `icm-paper`, vier
  Claims, fünf typisierten Beziehungen und einem Routenverweis; Konzept 14
  verlinkt nun auf das neue Konzept; `_tools/index.py` um zwei
  Darstellungseinträge für den neuen Knoten ergänzt; `CONTEXT.md` nennt
  16 Konzepte und 48 Beziehungen; beide Vorschaubilder aus den neu gebauten
  HTML-Dateien neu erzeugt.
- **Dateien:** `concepts/16_interpretable-context-methodology.md`,
  `sources/icm-paper.md`, `sources/raw/icm-paper.md`, die vier neuen Claims
  in `claims/`, `_meta/beziehungen.md`, `CONTEXT.md`,
  `concepts/14_graph-orchestrierung.md`, `_tools/index.py`, neu gebaute
  Kataloge und Visualisierungen.
- **Prüfung:** `python -I _tools/check.py` – PASS: 50 veröffentlichte Notizen,
  53 Blockzitate, 48 typisierte Beziehungen, 16 Konzeptknoten im Linkgraphen,
  0 Fehler.
- **Freigabe:** getrennter Prüf-Agent `pruefer`, 2026-12-20; drei Auflagen
  erfüllt (alle fünf Prinzipien im Rohauszug; Delegation in Konzept 16 nicht
  ausgeschlossen; Evidenz- und Grenzaussagen als Autorenaussagen attributiert
  und die fünf Schichten an `icm-stufenvertrag` angebunden).
- **Nachkontrolle:** **PASS** durch `pruefer`, 2026-12-20; Delta vollständig,
  keine unfreigegebene Änderung, beide Vorschauen aktuell und visuell geprüft.

## 2026-12-21 — 2026-12-21-forschungsfrage-autoresearch-mechanik-fuer-llm-w

- **Änderung:** Quelle `autoresearch` mit Rohauszug, zwei Claims (Messwert-Schleife; kein Bezug zum LLM-Wiki im Textbestand) und ein Absatz mit zwei Verweisen in Konzept 08 „Wo es endet“.
- **Dateien:** `sources/autoresearch.md`, `sources/raw/autoresearch.md`, `claims/autoresearch-mechanik.md`, `claims/autoresearch-kein-llm-wiki-bezug.md`, `concepts/08_ausfuehrbare-pruefungen.md`, neu gebaute Kataloge und Visualisierungen.
- **Prüfung:** `check.py` PASS (53 Notizen, 57 Blockzitate, 48 Beziehungen, 16 Konzeptknoten, 0 Fehler). `links.py` meldet drei vorhandene defekte Verweise in `_pilot/`, außerhalb dieses Falls.
- **Freigabe:** Joachim, Revision 1, 2026-12-21. Nachkontrolle durch Mensch oder Prüf-Agent ausstehend.

## 2026-12-21 — 2026-12-20-llm-wiki-als-konzept-aufnehmen

- **Änderung:** Konzept 17 `llm-wiki` mit Quelle `llm-wiki` und Rohauszug (fester Gist-Commit `ac46de1`), vier Claims, sechs Beziehungszeilen, Navigationsverweise in 03, 04 und 16, Route und Zähler in `CONTEXT.md`, Darstellungseinträge in `_tools/index.py`.
- **Dateien:** `concepts/17_llm-wiki.md`, `sources/llm-wiki.md`, `sources/raw/llm-wiki.md`, `claims/llm-wiki-*.md` (vier), `_meta/beziehungen.md`, `CONTEXT.md`, `concepts/03_kontext-kuratierung.md`, `concepts/04_repo-als-gedaechtnis.md`, `concepts/16_interpretable-context-methodology.md`, `_tools/index.py`, neu gebaute Kataloge und Visualisierungen.
- **Prüfung:** `check.py` PASS (59 Notizen, 67 Blockzitate, 54 Beziehungen, 17 Konzeptknoten, 0 Fehler). `links.py` meldet die drei vorhandenen defekten Verweise in `_pilot/`.
- **Freigabe:** Joachim, Revision 1, 2026-12-21. Nachkontrolle durch Mensch oder Prüf-Agent ausstehend.
