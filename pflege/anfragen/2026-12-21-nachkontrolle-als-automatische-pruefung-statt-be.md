---
type: pflege-auftrag
id: 2026-12-21-nachkontrolle-als-automatische-pruefung-statt-be
titel: "Nachkontrolle als automatische Prüfung statt Bestätigung"
status: eingegangen
erstellt: 2026-12-21
ausloeser: "Nutzerhinweis nach den Umsetzungen 2026-12-21: Die Nachkontrolle im Pflegevertrag (Schritt 6) ist unklar. Sie soll kein menschlicher Bestätigungsschritt sein. Der Mensch greift nur ein, wenn er etwas zu bemängeln hat. Gefragt ist, ob noch automatisch etwas zu prüfen ist."
betroffen: [menschliche-verantwortung, ausfuehrbare-pruefungen]
---
# Pflegeauftrag: Nachkontrolle als automatische Prüfung statt Bestätigung

## Auslöser und Beobachtung

Der Pflegevertrag ([pflege/CONTEXT.md, Schritt 6](../CONTEXT.md)) und die Stufe 02
([02_anwenden, Check](../02_anwenden/CONTEXT.md)) verlangen eine Nachkontrolle durch
„einen Menschen oder den getrennten Prüf-Agenten“, die den Diff mit der Analyse vergleicht.
Die Umsetzungen vom 2026-12-21 zeigen: Der Schritt ist nicht als Zustand modelliert.
Beide Fälle stehen auf `umgesetzt`, die Nachkontrolle ist nur als Fließtext im Ergebnis
und im Log vermerkt. Das ist unklar und erzeugt Overhead, ohne dass ein Befund entsteht.

## Gewünschte Wirkung

- Die Nachkontrolle ist eine automatische Prüfung, die aus dem freigegebenen Delta folgt:
  Stimmen die tatsächlich geänderten Dateien mit dem Delta überein, und bestehen die Prüfungen?
- Kein menschlicher Bestätigungsvermerk als Pflichtschritt. Der Mensch äußert sich nur,
  wenn er etwas zu bemängeln hat; dann entsteht ein neuer Vorgang.
- Offen ist, was automatisch geprüft werden kann (siehe Analyse).

Ausdrücklich nicht: Eine Pflicht zum Gegenlesen jedes Diffs; eine neue Statusflut.

## Bekannte betroffene Dateien

- `pflege/CONTEXT.md` (Schritt 6)
- `pflege/02_anwenden/CONTEXT.md` (Check)
- `_tools/entscheidungen.py` (falls eine Delta-Prüfung als Befehl kommt)
- `_meta/schema.md` (falls neue Statuswerte nötig sind)

## Grenzen

Keine rückwirkende Änderung der beiden abgeschlossenen Fälle. Freigabe der Änderung am Vertrag
nur durch einen Menschen.
