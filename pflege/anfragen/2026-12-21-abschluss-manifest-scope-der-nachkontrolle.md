---
type: pflege-auftrag
id: 2026-12-21-abschluss-manifest-scope-der-nachkontrolle
titel: "Abschluss Manifest-Scope der Nachkontrolle"
status: eingegangen
erstellt: 2026-12-21
ausloeser: "Folgefall zu 2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen. Dort ist die Änderung an der Nachkontrolle umgesetzt und im Probelauf geprüft. Die Nachkontrolle selbst lief nach der alten Regel und setzte den Vorgang auf blockiert, weil drei fremde untracked Dateien eines parallelen Vorgangs entstanden. Joachim hat den Folgefall angefordert."
betroffen: []
---
# Pflegeauftrag: Abschluss Manifest-Scope der Nachkontrolle

## Auslöser und Beobachtung

Der Vorgang [Manifest-Scope der Nachkontrolle eingrenzen](../entscheidungen/2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen.md)
ist `blockiert`. Die Änderung an `_tools/entscheidungen.py`, `pflege/CONTEXT.md` und
`_templates/pflege-ergebnis.md` ist umgesetzt. Ein Probelauf in einer Kopie des Arbeitsbaums hat
die vier Fälle wie erwartet durchlaufen. Der Vorgang selbst prüfte nach der alten Regel, weil sein
Manifest vor der Änderung gestartet wurde.

## Gewünschte Wirkung

- Den Abschluss des Vorgangs mit einem Manifest nach der neuen Regel dokumentieren
  (`nachkontrolle_version: 2`).
- Der Ursprungsvorgang bleibt `blockiert`; sein Ergebnis wird um einen Verweis auf diesen
  Folgefall ergänzt.

Ausdrücklich nicht: keine Änderung am Werkzeug, keine Änderung an den Dateien des parallelen
Vorgangs `skills-as-folders-korrektur-der-nachkontrolle`, keine Änderung an Inhalten des Bestands.

## Bekannte betroffene Dateien

- `pflege/02_anwenden/output/2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen.md` (Verweis)
- `pflege/02_anwenden/output/2026-12-21-abschluss-manifest-scope-der-nachkontrolle.md` (neu)
- `log.md` (Eintrag)

## Grenzen

- Die neue Regel erkennt fremde Änderungen nur als Hinweis. Ändert sich der parallele Vorgang
  während dieses Laufs an Dateien, die im Delta dieses Folgefalls liegen, blockiert der Lauf.
- Ein paralleler Vorgang bearbeitet dieselbe Nachkontrolle. Abstimmung vor weiteren Änderungen am
  Werkzeug.
- Freigabe durch einen Menschen oder einen getrennt benannten Prüf-Agenten.
