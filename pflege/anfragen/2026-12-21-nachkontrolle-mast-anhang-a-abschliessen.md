---
type: pflege-auftrag
id: 2026-12-21-nachkontrolle-mast-anhang-a-abschliessen
titel: "Nachkontrolle MAST Anhang A abschliessen"
status: eingegangen
erstellt: 2026-12-21
ausloeser: "Folgefall zu 2026-12-21-mast-anhang-a-aus-v1-belegen. Dort wurde das Delta umgesetzt und geprüft; die automatische Nachkontrolle setzte den Fall auf blockiert, weil der Manifest-Vergleich drei fremde untracked Dateien (Vorgang skills-as-folders-mit-sekundaerquelle-aufnehmen) als Abweichung erfasst. Joachim hat den Folgefall angefordert."
betroffen: []
---
# Pflegeauftrag: Nachkontrolle MAST Anhang A abschliessen

## Auslöser und Beobachtung

Der Fall [MAST Anhang A aus v1 belegen](../entscheidungen/2026-12-21-mast-anhang-a-aus-v1-belegen.md)
hat seine Umsetzung abgeschlossen. Die Nachkontrolle hat ihn auf `blockiert` gesetzt, weil
der Manifest-Vergleich den gesamten Arbeitsbaum erfasst. Die drei fremden Dateien entstanden
während des Laufs, gehören nicht zum Delta und wurden von diesem Lauf nicht angefasst.
`blockiert` erlaubt keinen erneuten Start der Nachkontrolle.

## Gewünschte Wirkung

- Den Abschluss des Falls nachvollziehbar dokumentieren: Die Nachkontrolle wird in einem
  eigenen Vorgang mit neuem Manifest nachgeholt. Dieser Vorgang ändert nur seine eigenen
  Dokumentationsdateien.
- Der Ursprungsfall bleibt `blockiert`; sein Ergebnis wird um einen Verweis auf den Folgefall
  ergänzt.

Ausdrücklich nicht: keine Änderung an Rohauszügen, Quellen, Claims oder Konzepten; keine
Änderung an den fremden Dateien; keine Änderung am Werkzeug `entscheidungen.py`; keine Änderung
an der Statusdatei des Ursprungsfalls.

## Bekannte betroffene Dateien

- `pflege/02_anwenden/output/2026-12-21-mast-anhang-a-aus-v1-belegen.md` (Verweis ergänzen)
- `pflege/02_anwenden/output/2026-12-21-nachkontrolle-mast-anhang-a-abschliessen.md` (neu)
- `log.md` (Eintrag)

## Grenzen

- Die Nachkontrolle des Folgefalls prüft nur Änderungen nach seinem Start. Die fremden Dateien
  gehören dann zur Ausgangslage. Ändert sich der fremde Vorgang während dieses Laufs weiter,
  blockiert die Nachkontrolle erneut.
- Die Scope-Frage des Manifests (ganzer Arbeitsbaum statt Dateien des Falls) ist kein Teil
  dieses Folgefalls. Sie wäre ein eigener Pflegefall.
- Freigabe durch einen Menschen oder einen getrennt benannten Prüf-Agenten.
