---
type: pflege-auftrag
id: 2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen
titel: "Manifest-Scope der Nachkontrolle eingrenzen"
status: eingegangen
erstellt: 2026-12-21
ausloeser: "Zwei Vorgänge sind an fremden untracked Dateien im Arbeitsbaum blockiert: 2026-12-21-mast-anhang-a-aus-v1-belegen (Nachkontrolle) und der Folgefall 2026-12-21-nachkontrolle-mast-anhang-a-abschliessen musste nur wegen der Ausgangslage umgangen werden. Joachim hat einen Pflegefall für den Manifest-Scope angefordert."
betroffen: []
---
# Pflegeauftrag: Manifest-Scope der Nachkontrolle eingrenzen

## Auslöser und Beobachtung

`_tracked_files()` in `_tools/entscheidungen.py` hasht beim Start einer Stufe 02 den gesamten
Arbeitsbaum (ohne Dot-Ordner, Caches und Manifeste). Die Nachkontrolle vergleicht danach den
ganzen Baum erneut. Jede Datei, die während des Laufs von einem anderen Vorgang angelegt oder
geändert wird, zählt als Abweichung vom Delta. Beobachtet am 2026-12-21: Drei untracked Dateien
des Vorgangs `skills-as-folders-mit-sekundaerquelle-aufnehmen` haben den Vorgang
`mast-anhang-a-aus-v1-belegen` auf `blockiert` gesetzt, obwohl dessen eigene Änderungen dem
Delta entsprachen.

Die Pflegeregel (pflege/CONTEXT.md, Schritt 6) verlangt, dass die Nachkontrolle die seit dem
Start geänderten Dateien mit dem Delta vergleicht. Die Regel nennt keine fremden Dateien.

## Gewünschte Wirkung

- Fremde Änderungen im Arbeitsbaum blockieren keinen Vorgang, solange sie nicht zum Delta
  des Vorgangs gehören. Sie werden aber sichtbar gemeldet.
- Änderungen des Vorgangs außerhalb seines Deltas bleiben ein Blockadegrund.
- Ein blockierter Vorgang kann nach Klärung nachkontrolliert werden, ohne einen Folgefall
  anzulegen.

Ausdrücklich nicht: keine Änderung an Inhalten des Bestands, keine Änderung an den fremden
Vorgängen, keine Aufhebung des Blockadestatus ohne menschliche Entscheidung, keine Lockerung
der Prüfungen `check.py` und `pruefen`.

## Bekannte betroffene Dateien

- `_tools/entscheidungen.py` (Funktionen `_tracked_files`, `nachkontrolle`, `start`)
- `pflege/CONTEXT.md` (Schritt 6, Nachkontrolle)

## Grenzen

- Die Änderung betrifft nur die Zuordnung von Dateien zum Vorgang; keine neue Stufe, keine
  neue Statusart, sofern nicht die Analyse eine solche vorschlägt und die Freigabe sie trägt.
- Freigabe durch einen Menschen oder einen getrennt benannten Prüf-Agenten.
