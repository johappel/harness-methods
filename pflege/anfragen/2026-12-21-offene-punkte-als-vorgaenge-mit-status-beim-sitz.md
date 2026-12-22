---
type: pflege-auftrag
id: 2026-12-21-offene-punkte-als-vorgaenge-mit-status-beim-sitz
titel: "Offene Punkte als Vorgänge mit Status beim Sitzungsstart"
status: eingegangen
erstellt: 2026-12-21
ausloeser: "Nutzerhinweis 2026-12-21: Offene Punkte wie die fehlende Nachkontrolle oder die defekten Verweise lagen nur im Chat. Sie müssen ein Status im Bestand sein und beim nächsten Start sofort erscheinen."
betroffen: [menschliche-verantwortung]
---
# Pflegeauftrag: Offene Punkte als Vorgänge mit Status beim Sitzungsstart

## Auslöser und Beobachtung

Die Offen-Liste nach dem Umsetzungslauf stand nur in der Antwort im Chat. Keine Datei
enthält sie, und eine neue Sitzung findet sie nicht. Der Bestand kennt bereits einen
Einstieg: Laut [AGENTS.md](../../AGENTS.md) liest ein interaktiver Chat ohne konkreten
Auftrag zuerst [_meta/entscheidungen.md](../../_meta/entscheidungen.md) und legt offene
Fälle vor. Diese Ansicht listet aber nur Entscheidungsblätter im Zustand
`wartet_auf_freigabe`. Offene Befunde ohne Entscheidung haben keinen Platz.

## Gewünschte Wirkung

- Jeder offene Punkt (Befund, Lücke, Architekturproblem, Prüfkonfiguration) ist ein
  Vorgang mit Status und Datei.
- `_meta/entscheidungen.md` zeigt alle Vorgänge, die nicht `umgesetzt` oder `abgelehnt`
  sind, als Einstieg beim nächsten Start.
- Der Einstieg in AGENTS.md verweist unverändert auf diese Ansicht.

Ausdrücklich nicht: Eine zweite Liste neben der Entscheidungsansicht; Vorgänge ohne
Datei.

## Bekannte betroffene Dateien

- `_tools/entscheidungen.py` (Ansicht `liste`)
- `_meta/schema.md` (neuer Statuswert `offen`, falls nötig)
- `AGENTS.md` (nur, falls der Einstiegstext angepasst werden muss)
- `pflege/CONTEXT.md` (Regel, dass Befunde als Vorgang geführt werden)

## Grenzen

Kein neues Register außerhalb von `pflege/`. Freigabe durch einen Menschen.
