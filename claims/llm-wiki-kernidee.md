---
type: claim
id: llm-wiki-kernidee
titel: "LLM-Wiki baut aus Rohquellen ein persistentes, verlinktes Markdown-Wiki auf, statt bei jeder Frage neu zu synthetisieren"
status: geprueft
geprueft: 2026-12-21
beleglage: begrenzt
quellen: [llm-wiki]
---
# Persistentes Wiki statt Neusynthese

## Behauptung

Im Idea File beschreibt der Autor ein Muster, in dem ein LLM aus Rohquellen
schrittweise ein persistentes, verlinktes Markdown-Wiki aufbaut und pflegt. Das
Wissen wird einmal verdichtet und laufend aktuell gehalten, statt bei jeder
Abfrage aus den Rohdokumenten neu abgeleitet zu werden.

## Beleg

> The idea here is different. Instead of just retrieving from raw documents at query time, the LLM incrementally builds and maintains a persistent wiki

— [Rohauszug LLM Wiki, Kernidee](../sources/raw/llm-wiki.md#kernidee)

> The knowledge is compiled once and then kept current, not re-derived on every query.

— [Rohauszug LLM Wiki, Kernidee](../sources/raw/llm-wiki.md#kernidee)

## Prüfung

Am 2026-12-21 gegen den Rohauszug des festen Gist-Commits `ac46de1` geprüft. Die
Zitate stimmen wörtlich überein. Das ist eine Beschreibung des Musters, kein
Nachweis, dass das Verfahren im Einsatz besser abschneidet als Retrieval.

## Sichere Formulierung

Das Idea File beschreibt ein Muster, in dem ein LLM ein persistentes, verlinktes
Wiki aus Rohquellen aufbaut und pflegt, statt bei jeder Frage neu zu synthetisieren.
Ob dies in der Praxis zu besseren Ergebnissen führt, ist damit nicht belegt.

## Grenzen

Ein einzelnes selbstveröffentlichtes Idea File ohne Implementierung und ohne
Evaluation. Der Begriff „LLM-Wiki“ wird in anderen Quellen womöglich anders
verwendet; diese Notiz gilt nur für die Fassung des Autors.
