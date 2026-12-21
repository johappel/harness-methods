---
type: claim
id: llm-wiki-schichten
titel: "LLM-Wiki trennt unveränderliche Rohquellen, eine vom LLM gepflegte Wiki-Schicht und ein Schema"
status: geprueft
geprueft: 2026-12-21
beleglage: begrenzt
quellen: [llm-wiki]
---
# Drei Schichten: Rohquellen, Wiki, Schema

## Behauptung

Das Idea File beschreibt drei Schichten: unveränderliche Rohquellen, eine
Wiki-Schicht, die ausschließlich das LLM schreibt, und ein Schema, das Struktur,
Konventionen und Abläufe festhält.

## Beleg

> These are immutable — the LLM reads from them but never modifies them.

— [Rohauszug LLM Wiki, Architektur](../sources/raw/llm-wiki.md#architektur)

> The LLM owns this layer entirely.

— [Rohauszug LLM Wiki, Architektur](../sources/raw/llm-wiki.md#architektur)

## Prüfung

Am 2026-12-21 gegen den Rohauszug des festen Gist-Commits `ac46de1` geprüft. Die
Zitate sind wörtlich übernommen. Die Trennung ist eine Architekturbeschreibung des
Autors, keine Messung ihres Nutzens.

## Sichere Formulierung

Das Idea File trennt Rohquellen, eine vom LLM gepflegte Wiki-Schicht und ein
Schema. Ob diese Trennung die Wartbarkeit verbessert, ist nicht belegt.

## Grenzen

Die Schichten sind ausdrücklich als Muster beschrieben, nicht als fest vorgegebene
Verzeichnisstruktur. Die Schreibzuständigkeit des LLM ersetzt nach dem Text keine
menschliche Prüfung; das Idea File macht dazu keine Aussage.
