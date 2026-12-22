---
type: pflege-auftrag
id: 2026-12-22-baureihenfolge-und-vorlage-offener-freigaben
titel: "Baureihenfolge und Vorlage offener Freigaben"
status: eingegangen
erstellt: 2026-12-22
ausloeser: "Fehlschlag beim Anwenden von Konzept 19; Rueckmeldung des Nutzers"
betroffen: []
---
# Pflegeauftrag: Baureihenfolge und Vorlage offener Freigaben

## Auslöser und Beobachtung

1. Die dokumentierte Reihenfolge baut den Linkgraphen vor `index.py`. Bei einem
   neuen Konzept ist er danach veraltet und `check.py` schlägt fehl.
2. Rückmeldung des Nutzers: Zu treffende Entscheidungen und Freigaben müssen
   immer vorgelegt werden. [AGENTS.md](../../AGENTS.md) verlangt das nur bei
   Chats ohne konkreten Auftrag.

## Gewünschte Wirkung

Die dokumentierten Befehle führen zu einer bestandenen Prüfung, und offene
Freigaben werden in jedem Chat vorgelegt.

## Bekannte betroffene Dateien

- `pflege/02_anwenden/CONTEXT.md`
- `AGENTS.md`

## Grenzen

Keine Änderung an Werkzeugen oder Wissensnotizen. Freigabe durch eine Person.
