# 02 Bearbeiten

## Inputs

- `../auftrag.md`
- `../01_verstehen/output/verstaendnis.md` (nur wenn `01_verstehen/check.md` mit `pass` beginnt)
- einschlägige Dateien aus `../../../_shared/` und vom Auftrag genannte Dateien
- Antworten unter `../../../Entscheidungen/entschieden/` mit passender `auftrag`-ID

## Aufgabe

1. Erstelle das verlangte Ergebnis in `output/`. Nimm so wenige Dateien wie
   möglich. Halte die im Auftrag vereinbarten Formate und Grenzen ein.
2. Kennzeichne jede Aussage, die nicht aus dem Eingang oder einer genannten
   Referenz stammt, ausdrücklich als `Annahme` oder `offen`. Quellen als Datei
   + Abschnitt oder URL + Abrufdatum nennen.
3. Erfinde keine Fakten, Zahlen, Zitate, Rechte oder Budgetzusagen. Keine
   Zusage an Dritte, kein Versand.
4. Nicht blockierende Unsicherheit wird ein Prüfhinweis: Vorlage
   `../../../_vorlagen/pruefhinweis.md`, Datei unter
   `../../../Pruefhinweise/offen/<auftrag-id>--<nr>.md`. Ort, Befund und die
   konkrete Prüffrage nennen; `artefakt_sha256` auf den aktuellen Stand setzen.
   Ist ohne Klärung keine verantwortbare Ausgabe möglich, stattdessen eine
   Entscheidung anfordern wie in Stufe 01 und stoppen.
5. `check.md` nach dem Abschnitt „Check“ anlegen.
6. Bei `pass`: In `../auftrag.md` Fortschritt 02 abhaken, Prüfhinweise
   verlinken, `aktualisiert` setzen.

## Outputs

- `output/…` (die eigentlichen Arbeitsartefakte)
- `check.md`
- ggf. Prüfhinweise unter `Pruefhinweise/offen/`
- ggf. ein Entscheidungsantrag unter `Entscheidungen/offen/`

## Check

`check.md`, erste Zeile `pass`, nur wenn das verlangte Ergebnis in `output/`
liegt, alle Außenaussagen belegt oder als Annahme markiert sind und keine
blockierende Frage offen ist. Sonst `fail: <Grund>` und stoppen.
