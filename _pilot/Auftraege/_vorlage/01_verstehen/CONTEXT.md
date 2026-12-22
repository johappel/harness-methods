# 01 Verstehen

## Inputs

- `../auftrag.md`
- der dort genannte Eingang unter `../../../Eingang/verarbeitet/`
- bei Bedarf einschlägige Dateien aus `../../../_shared/`

## Aufgabe

1. Fasse den Auftrag in eigenen Worten zusammen: Anlass, Adressat, gewünschtes
   Ergebnis, Frist, Grenzen.
2. Trenne, was im Eingang steht, von dem, was du annimmst. Nenne fehlende
   Informationen.
3. Kann die nächste Stufe ohne menschliche Entscheidung beginnen? Wenn nein –
   etwa weil Ziel, Umfang oder Ausgangsrichtung strittig sind:
   - Antrag aus `../../../_vorlagen/entscheidung.md` anlegen unter
     `../../../Entscheidungen/offen/<auftrag-id>--<kurzthema>.md`;
   - `artefakt` und `artefakt_sha256` auf die Datei beziehen, um die es geht;
   - in `../auftrag.md` `status: wartet_auf_entscheidung` setzen und hier
     stoppen. Noch kein `pass` für diese Stufe eintragen.
4. Sonst `output/verstaendnis.md` anlegen mit: Ziel, Adressat, gewünschtes
   Ergebnis, Frist, Grenzen, Fakten aus dem Eingang, Annahmen, offene Punkte,
   nächster Schritt.
5. `check.md` nach dem Abschnitt „Check“ anlegen.
6. Bei `pass`: `../auftrag.md` aktualisieren – Fortschritt 01 abhaken,
   `aktualisiert` setzen.

## Outputs

- `output/verstaendnis.md`
- `check.md`
- bei Bedarf ein Entscheidungsantrag unter `Entscheidungen/offen/`

## Check

`check.md`, erste Zeile `pass`, wenn die Zusammenfassung vollständig ist und
offene Punkte nicht verschwiegen werden. Sonst `fail: <Grund>` und stoppen.
