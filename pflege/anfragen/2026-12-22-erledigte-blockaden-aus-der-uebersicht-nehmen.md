---
type: pflege-auftrag
id: 2026-12-22-erledigte-blockaden-aus-der-uebersicht-nehmen
titel: "Erledigte Blockaden aus der Uebersicht nehmen"
status: eingegangen
erstellt: 2026-12-22
ausloeser: "Die Übersicht offener Entscheidungen zeigt sieben erledigte Fälle als blockiert."
betroffen: []
---
# Pflegeauftrag: Erledigte Blockaden aus der Uebersicht nehmen

## Auslöser und Beobachtung

[Die Übersicht](../../_meta/entscheidungen.md) führt sieben Fälle unter „Blockiert“,
die inhaltlich erledigt sind. Laut [Pflegevertrag](../CONTEXT.md) ist `blockiert` ein
historischer Endzustand und sagt nicht, ob der Punkt noch offen ist.

## Gewünschte Wirkung

Ein erledigter Blockadefall wird markiert und verschwindet aus der Übersicht. Status,
Blatt und Verlauf bleiben erhalten. Kein neuer Zustand, keine Wiederaufnahme.

## Bekannte betroffene Dateien

- `_tools/entscheidungen.py`
- `pflege/CONTEXT.md`

## Grenzen

Keine Änderung an Konzepten, Claims oder Quellen. Freigabe durch einen Menschen.
