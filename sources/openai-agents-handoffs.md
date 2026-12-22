---
type: source
key: openai-agents-handoffs
titel: "Handoffs – OpenAI Agents SDK (Python)"
urheber: "OpenAI"
datum: unbekannt
quelle: https://openai.github.io/openai-agents-python/handoffs/
quelle_typ: anbieterdokumentation
status: geprueft
abgerufen: 2026-12-21
roh: raw/openai-agents-handoffs.md
---
# OpenAI Agents SDK – Handoffs – Quellennotiz

## Was die Quelle ist

Die offizielle Dokumentation der Handoff-Funktion im OpenAI Agents SDK, Python-Fassung.
Die Seite nennt kein Datum und keine SDK-Version; die Aussagen sind deshalb nicht
einer Version zuordenbar. Genutzt wird der [Rohauszug](raw/openai-agents-handoffs.md).

## Kernaussagen

- Ein Handoff übergibt eine Aufgabe von einem Agenten an einen anderen
  ([definition](raw/openai-agents-handoffs.md#definition)).
- Standardmäßig sieht der übernehmende Agent die volle bisherige Gesprächshistorie;
  ein Input-Filter kann sie verändern
  ([verlauf](raw/openai-agents-handoffs.md#verlauf),
  [input-filter](raw/openai-agents-handoffs.md#input-filter)).
- Die Seite empfiehlt, Handoffs in den Agenten-Anweisungen zu erwähnen
  ([prompt](raw/openai-agents-handoffs.md#prompt)).

## Wo sie endet

- Handoffs bleiben innerhalb eines einzelnen Laufs
  ([grenze](raw/openai-agents-handoffs.md#grenze)). Über Prozessgrenzen hinweg
  sagt die Seite nichts.
- Die Seite beschreibt eine Funktion, keinen Nutzen. Sie vergleicht Handoffs nicht
  mit anderen Koordinationsformen; das Abgrenzungsmerkmal, das die Seite nennt,
  ist knapp.
- Anbieterdokumentation ohne Datum oder Version.

## Verwandte Konzepte

- [15 Agenten-Schwärme](../concepts/15_agenten-schwaerme.md)
- [14 Graph-Orchestrierung](../concepts/14_graph-orchestrierung.md)
