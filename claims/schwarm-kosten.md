---
type: claim
id: schwarm-kosten
titel: "Mehr-Agenten-Systeme verbrauchen laut Anthropic in eigenen Daten etwa 15-mal so viele Token wie Chats"
status: geprueft
geprueft: 2026-12-20
beleglage: begrenzt
quellen: [anthropic-multiagent]
---
# Tokenkosten von Mehr-Agenten-Systemen nach Anthropic

## Behauptung

In Anthropics Daten verbrauchen Agenten rund 4-mal so viele Token wie
Chat-Interaktionen und Multi-Agenten-Systeme rund 15-mal so viele wie Chats.
Für wirtschaftliche Tragfähigkeit brauche es Aufgaben, deren Wert hoch genug
ist, um die Mehrkosten zu tragen.

## Beleg

> In our data, agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats.

— [Rohauszug Anthropic Multi-Agent Research](../sources/raw/anthropic-multiagent.md#kosten)

> For economic viability, multi-agent systems require tasks where the value of the task is high enough to pay for the increased performance.

— [Rohauszug Anthropic Multi-Agent Research](../sources/raw/anthropic-multiagent.md#kosten)

## Prüfung

Am 2026-12-20 gegen den Rohauszug des Anthropic-Engineeringbeitrags geprüft.
Die Faktoren beziehen sich auf „our data“ und „chat interactions“ im
Research-Kontext des Anbieters; es sind keine allgemeinen Messwerte.

## Sichere Formulierung

„Anthropic berichtet aus eigenen Daten von rund 4-mal mehr Token für Agenten und
rund 15-mal mehr Token für Mehr-Agenten-Systeme als für Chats. Nach ihrer
Einschätzung lohnt sich das nur für Aufgaben mit ausreichend hohem Wert.“

## Grenzen

Anbieterangaben aus dem Betrieb eines Rechercheprodukts; Stichprobe,
Messverfahren und Übertragbarkeit sind nicht unabhängig nachprüfbar. Die Zahlen
sind keine allgemeine Kostenprognose für Softwareentwicklung.
