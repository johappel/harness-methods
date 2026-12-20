---
type: claim
id: artefakt-uebergabe
titel: "Anthropic empfiehlt für bestimmte Subagenten-Ergebnisse persistente Artefakte und nur leichte Verweise an den Lead"
status: geprueft
geprueft: 2026-12-20
beleglage: begrenzt
quellen: [anthropic-multiagent]
---
# Artefaktübergabe statt Umweg über den Lead

## Behauptung

Anthropic empfiehlt für bestimmte Ergebnisse ein Artefaktmuster: Subagenten
speichern ihre Arbeit in externen Systemen und geben nur leichte Verweise an
den Koordinator zurück, statt alles durch den Lead zu schleusen. Das vermeide
laut Beitrag Informationsverlust und Token-Overhead beim Kopieren großer
Ausgaben.

## Beleg

> Rather than requiring subagents to communicate everything through the lead agent, implement artifact systems where specialized agents can create outputs that persist independently. Subagents call tools to store their work in external systems, then pass lightweight references back to the coordinator. This prevents information loss during multi-stage processing and reduces token overhead from copying large outputs through conversation history.

— [Rohauszug Anthropic Multi-Agent Research](../sources/raw/anthropic-multiagent.md#artefakte)

## Prüfung

Am 2026-12-20 gegen den Rohauszug des Anthropic-Engineeringbeitrags geprüft.
Die Empfehlung steht im Anhang des Beitrags und bezieht sich auf strukturierte
Ergebnisse wie Code, Berichte oder Datenvisualisierungen.

## Sichere Formulierung

„Anthropic beschreibt als Praxis für geeignete Ergebnisse: Subagenten legen ihre
Arbeit in externen Systemen ab und geben nur leichte Verweise an den
Koordinator. Das vermeide Informationsverlust und Token-Overhead beim Kopieren
großer Ausgaben durch die Unterhaltung.“

## Grenzen

Erfahrungsbasierte Empfehlung aus einem Anbieterbericht, kein kontrollierter
Vergleich. Persistente Artefakte brauchen Zugriffs- und Rechtegrenzen und eine
Versionierung; der Beitrag behandelt diese nicht.
