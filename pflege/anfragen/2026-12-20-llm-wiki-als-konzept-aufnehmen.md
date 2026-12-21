---
type: pflege-auftrag
id: 2026-12-20-llm-wiki-als-konzept-aufnehmen
titel: "LLM-Wiki als Konzept aufnehmen"
status: eingegangen
erstellt: 2026-12-20
ausloeser: "Übernahmevorschlag nach Pilotauftrag 20261220-llm-wiki-abgleich: Die Nutzerfrage, wie weit LLM-Wiki zu den Konzepten des Bundles passt, soll nicht nur im Pilot beantwortet bleiben."
betroffen: [kontext-kuratierung, repo-als-gedaechtnis, ausfuehrbare-pruefungen, menschliche-verantwortung, deterministische-leitplanken, interpretable-context-methodology]
---
# Pflegeauftrag: LLM-Wiki als Konzept aufnehmen

## Auslöser und Beobachtung

Der abgeschlossene Pilotauftrag `20261220-llm-wiki-abgleich` hat Andrej
Karpathys Idea File „LLM Wiki“ (April 2026) ausgewertet und mit fünf Konzepten
des Wissens-Bundles verglichen:
[Abgleich](../../_pilot/Auftraege/20261220-llm-wiki-abgleich/02_bearbeiten/output/llm-wiki-abgleich.md)
und
[Abschlussbericht](../../_pilot/Abschluesse/20261220-llm-wiki-abgleich.md).

Im Bundle gibt es bisher weder eine Quelle noch ein Konzept zu LLM-Wiki. Der
Pilotabgleich sieht starke Deckung bei dauerhaftem Markdown-Gedächtnis,
kuratierten Quellen und wiederkehrender Pflege; Unterschiede bestehen bei
ausführbaren Prüfungen, menschlicher Freigabe und der Frage, wer die
Wissensschicht schreibt. Die Pilotanalyse ist kein Bestandsbeleg. Ob und wie
die Beobachtung in den Bestand gehört, muss die Pflegeanalyse mit eigenem
Quellen- und Claimdelta klären.

## Gewünschte Wirkung

Prüfen, ob LLM-Wiki als eigenständiges Konzept (`llm-wiki`, nächste Nummer 17,
Cluster `arbeitsweise`) aufgenommen werden soll: was das Muster ist, wie es
arbeitet, wo es endet und wie es sich zu den vorhandenen Konzepten verhält.
Dazu gehören nach dem Pflegevertrag Quellen, Claims, eine Konzeptnotiz,
begründete Beziehungen sowie die nötigen Anpassungen an Route und Darstellung.

Ausdrücklich nicht: das Wissens-Bundle auf eine andere Methode umstellen, ein
neues Cluster einführen, den Pilot als LLM-Wiki ausbauen, den Nutzen von
LLM-Wiki als empirisch belegt darstellen oder mehrere Begriffsverwendungen
ohne eigenen Beleg zusammenziehen.

## Bekannte betroffene Dateien

- `sources/raw/llm-wiki.md`, `sources/llm-wiki.md` (neu)
- `claims/llm-wiki-*.md` (neu)
- `concepts/17_llm-wiki.md` (neu)
- `_meta/beziehungen.md`
- `CONTEXT.md`, ggf. `concepts/03_kontext-kuratierung.md`,
  `concepts/04_repo-als-gedaechtnis.md` (nur Navigationsverweise)
- `_tools/index.py` (nur Darstellung des neuen Knotens)
- `_meta/graph.jsonl`, `_meta/viz.html`, `_meta/beziehungen.html`,
  `_meta/beziehungen.svg`, die Regal-Indizes, Vorschaubilder und
  `_meta/check.md` (ausschließlich über die vorgesehenen Werkzeuge)
- `pflege/02_anwenden/output/2026-12-20-llm-wiki-als-konzept-aufnehmen.md`, `log.md`

## Grenzen

Eine Primärquelle: Karpathys Idea File. Keine Literaturübersicht, keine
Rezeptions- oder Wirksamkeitsbehauptung. Die Analyse wird von einem Menschen
oder einem getrennt benannten Prüf-Agenten freigegeben; der analysierende Agent
gibt nicht selbst frei. Umgesetzt wird nur das freigegebene Delta.
