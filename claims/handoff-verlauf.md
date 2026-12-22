---
type: claim
id: handoff-verlauf
titel: "Im OpenAI Agents SDK erhält der übernehmende Agent bei einem Handoff standardmäßig die volle Gesprächshistorie"
status: geprueft
geprueft: 2026-12-21
beleglage: begrenzt
quellen: [openai-agents-handoffs]
---
# OpenAI Agents SDK: Handoff übergibt die Historie

## Behauptung

Bei einem Handoff im OpenAI Agents SDK sieht der übernehmende Agent standardmäßig
die gesamte bisherige Gesprächshistorie. Ein Input-Filter kann sie verändern. Handoffs
bleiben innerhalb eines einzelnen Laufs.

## Beleg

> When a handoff occurs, it's as though the new agent takes over the conversation, and gets to see the entire previous conversation history.

— [Rohauszug OpenAI Handoffs](../sources/raw/openai-agents-handoffs.md#verlauf)

> Handoffs stay within a single run.

— [Rohauszug OpenAI Handoffs](../sources/raw/openai-agents-handoffs.md#grenze)

## Prüfung

Am 2026-12-21 gegen den Volltext der Dokumentation geprüft: beide Sätze wörtlich
vorhanden (Abschnitt „Input filters“, dort auch die Notiz zum Laufbereich). Die Seite
nennt keine SDK-Version und kein Datum.

## Sichere Formulierung

Laut OpenAI-Dokumentation des Agents SDK (Python, ohne Versionsangabe) erhält der
übernehmende Agent bei einem Handoff standardmäßig die Gesprächshistorie; ein
Input-Filter kann sie verändern. Handoffs gelten innerhalb eines Laufs.

## Grenzen

Anbieterdokumentation ohne Versionsangabe; die Funktionsbeschreibung kann sich mit
neueren SDK-Versionen ändern. Die Seite beschreibt die Funktion, nicht ihre Wirkung
auf Ergebnisse.
