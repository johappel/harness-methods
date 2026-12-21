---
type: claim
id: llm-wiki-betrieb
titel: "LLM-Wiki beschreibt Ingest, Query und Lint als wiederkehrende Operationen mit Index und Log"
status: geprueft
geprueft: 2026-12-21
beleglage: begrenzt
quellen: [llm-wiki]
---
# Ingest, Query, Lint, Index und Log

## Behauptung

Das Idea File beschreibt drei wiederkehrende Operationen: Ingest (neue Quelle
verarbeiten), Query (Fragen gegen das Wiki beantworten) und Lint (periodische
Gesundheitsprüfung). Gute Antworten können als Seiten zurückfließen. `index.md`
katalogisiert inhaltlich, `log.md` protokolliert chronologisch.

## Beleg

> Lint. Periodically, ask the LLM to health-check the wiki.

— [Rohauszug LLM Wiki, Operationen](../sources/raw/llm-wiki.md#operationen)

> The important insight: good answers can be filed back into the wiki as new pages.

— [Rohauszug LLM Wiki, Operationen](../sources/raw/llm-wiki.md#operationen)

> index.md is content-oriented. It's a catalog of everything in the wiki

— [Rohauszug LLM Wiki, Index und Log](../sources/raw/llm-wiki.md#index-und-log)

> log.md is chronological. It's an append-only record of what happened and when

— [Rohauszug LLM Wiki, Index und Log](../sources/raw/llm-wiki.md#index-und-log)

## Prüfung

Am 2026-12-21 gegen den Rohauszug des festen Gist-Commits `ac46de1` geprüft. Die
Zitate sind wörtlich übernommen. Die Operationen sind eine Beschreibung im Text,
ohne Nachweis einer Umsetzung.

## Sichere Formulierung

Das Idea File beschreibt Ingest, Query und Lint als wiederkehrende Operationen,
ergänzt durch einen Index und ein chronologisches Log. Ob diese Abläufe in der
Praxis tragen, ist damit nicht belegt.

## Grenzen

Die Operationen sind nicht ausführbar spezifiziert: Ob Lint Fehler findet, bleibt
eine Modellleistung ohne unabhängiges Signal. Die Angaben zum Index-Ansatz sind
Erfahrungen des Autors.
