---
type: pflege-auftrag
id: 2026-12-21-skills-as-folders-korrektur-der-nachkontrolle
titel: "Skills-as-Folders Korrektur der Nachkontrolle"
status: eingegangen
erstellt: 2026-12-21
ausloeser: "Nutzer-Entscheidung im Chat am 2026-12-21: Korrekturvorgang anlegen, nach der Blockade der Nachkontrolle im Vorgang 2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen."
betroffen: []
---
# Pflegeauftrag: Skills-as-Folders Korrektur der Nachkontrolle

## Auslöser und Beobachtung

Der Vorgang [2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen](2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen.md)
ist `blockiert`. Die Stufe 02 hat die Inhalte umgesetzt, die Prüfungen laufen
grün. Die Nachkontrolle hat trotzdem blockiert, aus drei Gründen:

1. Das Delta steht in der Analyse unter Abschnitt 5; die Nachkontrolle liest Abschnitt 4.
2. `_tools/index.py` wurde für Konzept 18 geändert, ohne im Delta zu stehen.
3. Die Analyse nennt `beleglage: mittel` für `skills-als-ordner`; umgesetzt ist `begrenzt`.

Der Vorgang bleibt unverändert `blockiert`.

## Gewünschte Wirkung

Der bereits vorhandene Bestandsstand wird als freigabefähiges Delta dokumentiert:
die Quellen, Claims, das Konzept 18, die Navigationslinks, die Beziehungszeilen
und die Änderung an `_tools/index.py`. Die Stufe 02 prüft nur, ob der Bestand
diesem Delta entspricht, und führt die Prüfungen aus. Sie legt keine Inhalte neu an.

Ausdrücklich nicht: keine inhaltliche Änderung an Quellen, Claims oder Konzept 18.

## Bekannte betroffene Dateien

- siehe Analyse des Korrekturvorgangs

## Grenzen

- Freigabe durch Joachim über das Entscheidungsblatt (A/B/C).
- Die Nachkontrolle vergleicht nur Änderungen ab Start der Stufe 02.
