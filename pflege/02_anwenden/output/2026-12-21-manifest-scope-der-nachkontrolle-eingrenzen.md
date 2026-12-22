---
type: pflege-ergebnis
id: 2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen
status: blockiert
abgeschlossen: 2026-12-21
analyse: "../../01_analyse/output/2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen.md"
geaenderte_dateien: ["_tools/entscheidungen.py", "pflege/CONTEXT.md", "_templates/pflege-ergebnis.md", "log.md", "pflege/02_anwenden/output/2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen.md"]
---
# Pflegeergebnis: Manifest-Scope der Nachkontrolle eingrenzen

## Umsetzung

Freigegeben als Revision 1 durch Joachim am 2026-12-21 (Option A). Umgesetzt:

- `_tools/entscheidungen.py`: Neue Funktionen `_declared_files` (liest `geaenderte_dateien`) und
  `_scope_findings` (drei Regeln: gelistete Dateien liegen im Delta oder bei den Vorgangsdateien;
  geänderte Delta-Dateien stehen in der Liste; alle übrigen Änderungen sind fremd und blockieren
  nicht). `start` schreibt im Manifest `nachkontrolle_version: 2`. `nachkontrolle` wendet die neuen
  Regeln nur an, wenn diese Version im Manifest steht; ältere Manifeste werden wie bisher geprüft.
- `pflege/CONTEXT.md`, Schritt 6: Regeln und Feld beschrieben.
- `_templates/pflege-ergebnis.md`: Frontmatter-Feld `geaenderte_dateien` und Hinweis im Abschnitt
  „Geänderte Dateien“.
- Fremde Änderungen werden im Verlauf des Entscheidungsblatts festgehalten.

Hinweis zur Reichweite: Dieser Vorgang wurde mit dem alten Startcode gestartet. Sein Manifest trägt
keine `nachkontrolle_version`, daher prüft seine Nachkontrolle nach der alten Regel. Die neuen
Regeln gelten ab dem nächsten Start.

## Nachkontrolle: blockiert

Die Nachkontrolle dieses Vorgangs lief nach der alten Regel (Manifest ohne `nachkontrolle_version`).
Sie hat drei untracked Dateien eines anderen Vorgangs als Abweichung gemeldet:
`pflege/anfragen/2026-12-21-skills-as-folders-korrektur-der-nachkontrolle.md`,
`pflege/01_analyse/output/2026-12-21-skills-as-folders-korrektur-der-nachkontrolle.md` und
`pflege/entscheidungen/2026-12-21-skills-as-folders-korrektur-der-nachkontrolle.md`. Diese Dateien
entstanden während des Laufs und gehören nicht zum Delta. Nach der neuen Regel wären sie nur als
fremde Änderungen gemeldet worden. Die Nachkontrolle dieses Vorgangs ist damit selbst ein Beispiel
für das Problem, das er behebt. Der Status bleibt `blockiert`; ein erneuter Lauf ist nicht vorgesehen.

Der Abschluss wird im Folgefall [Abschluss Manifest-Scope der Nachkontrolle](./2026-12-21-abschluss-manifest-scope-der-nachkontrolle.md)
dokumentiert. Der Status dieses Vorgangs bleibt `blockiert`.

## Probelauf

In einer Kopie des Arbeitsbaums (ohne `.git`) wurden vier Testvorgänge vollständig durchlaufen
(freigeben, start, Änderung, nachkontrolle). Die Testdateien liegen nur in der Kopie.

- Gelistet, fremde Datei vorhanden: `umgesetzt`; der Verlauf nennt die fremde Datei. Erwartet, Ergebnis wie erwartet.
- Delta-Datei geändert, nicht gelistet: `blockiert` mit „Delta-Datei geändert, aber nicht gelistet“. Wie erwartet.
- Gelistet, aber außerhalb des Deltas: `blockiert` mit „gelistet, aber außerhalb des Deltas“. Wie erwartet.
- Feld fehlt: `blockiert` mit „geaenderte_dateien fehlt im 02-Output“. Wie erwartet.

## Ausgeführte Prüfungen

- `python -I -c "ast.parse(...)"` auf `_tools/entscheidungen.py` – Syntax ok
- `python -I _tools/entscheidungen.py pruefen` – 15 Entscheidungen konsistent
- `python -I _tools/check.py` und `python -I _tools/index.py` – siehe Nachkontrolle

## Abweichungen und offene Punkte

- Keine Abweichung vom freigegebenen Delta.
- Die Fremdänderungen bleiben im Bericht sichtbar. Eigene Änderungen außerhalb des Deltas, die der
  Vorgang nicht listet, werden nicht erkannt. Das ist die bekannte Vertrauensannahme aus der Analyse.
- Die Wiederaufnahme blockierter Vorgänge ist nicht Teil dieses Vorgangs.
- Der Ursprungsfall `2026-12-21-mast-anhang-a-aus-v1-belegen` bleibt `blockiert`.
