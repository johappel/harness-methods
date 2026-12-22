# 03 Abschluss

## Inputs

- `../auftrag.md`
- `../01_verstehen/` und `../02_bearbeiten/` mit `output/` und `check.md`
- einschlägige Antworten unter `../../../Entscheidungen/entschieden/`
- offene Prüfhinweise unter `../../../Pruefhinweise/offen/`

## Aufgabe

1. Nur abschließen, wenn beide vorigen `check.md` mit `pass` beginnen und keine
   unbeantwortete blockierende Entscheidung offen ist. Sonst `check.md` mit
   `fail: <Grund>` anlegen und nicht abschließen.
2. `../../../Abschluesse/<id>.md` aus
   `../../../_vorlagen/abschlussbericht.md` erstellen. Der Bericht nennt:
   Ergebnis, erzeugte oder geänderte Dateien, durchgeführte Prüfungen und ihren
   Stand, getroffene Entscheidungen, offene Prüfhinweise, bewusst nicht Getanes
   und den nächsten Schritt.
3. `../auftrag.md` aktualisieren: Fortschritt 03 abhaken,
   `status: abgeschlossen`, `aktualisiert` setzen, Abschlussbericht verlinken.
4. `check.md` nach dem Abschnitt „Check“ anlegen.

## Outputs

- `../../../Abschluesse/<id>.md`
- `check.md`

## Check

`check.md`, erste Zeile `pass`, wenn der Bericht vollständig ist und alle Links
auf vorhandene Dateien zeigen; sonst `fail: <Grund>`.
