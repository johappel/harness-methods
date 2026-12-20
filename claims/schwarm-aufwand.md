---
type: claim
id: schwarm-aufwand
titel: "Anthropic nutzt in seinem Research-System Aufwandsregeln nach Aufgabenkomplexität"
status: geprueft
geprueft: 2026-12-20
beleglage: begrenzt
quellen: [anthropic-multiagent]
---
# Aufwandsregeln im Anthropic-Research-System

## Behauptung

Für sein Research-System nutzt Anthropic Regeln, die den Agenten- und
Werkzeugeinsatz an die Aufgabenkomplexität koppeln: einfache Faktenfragen mit
1 Agenten und 3-10 Werkzeugaufrufen, direkte Vergleiche mit 2-4 Subagenten und
10-15 Aufrufen je Subagent, komplexe Recherche mit mehr als 10 Subagenten mit
klar geteilten Zuständigkeiten.

## Beleg

> Agents struggle to judge appropriate effort for different tasks, so we embedded scaling rules in the prompts. Simple fact-finding requires just 1 agent with 3-10 tool calls, direct comparisons might need 2-4 subagents with 10-15 calls each, and complex research might use more than 10 subagents with clearly divided responsibilities.

— [Rohauszug Anthropic Multi-Agent Research](../sources/raw/anthropic-multiagent.md#aufwand)

## Prüfung

Am 2026-12-20 gegen den Rohauszug des Anthropic-Engineeringbeitrags geprüft.
Das „each“ im Zitat ordnet die 10-15 Aufrufe jedem Subagenten zu. Die Zahlen
gelten für das beschriebene Research-System.

## Sichere Formulierung

„Anthropic beschreibt für sein Research-System Aufwandsregeln: Eine einfache
Faktenfrage brauche 1 Agenten mit 3-10 Werkzeugaufrufen, ein direkter Vergleich
2-4 Subagenten mit je 10-15 Aufrufen, eine komplexe Recherche mehr als 10
Subagenten mit klar geteilten Zuständigkeiten.“

## Grenzen

Die Werte sind Anbieterangaben aus einem Rechercheprodukt und keine
allgemeinen Schwellenwerte. Eine Übertragung auf Coding oder andere Aufgaben
ist nicht belegt.
