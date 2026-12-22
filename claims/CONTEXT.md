# claims – Geprüfte Außenaussagen

Ein Job: Jede Zahl und jede Tatsachenbehauptung, auf die sich Konzepte stützen,
einzeln belegen, prüfen und sicher formulieren.

## Inputs

- Working: der passende Rohauszug unter `../sources/raw/` und die Quellennotiz.
- Reference: `../_meta/schema.md`, `../_templates/claim.md`.

Nicht laden: alle anderen Claims oder den gesamten Quellenbestand.

## Process

1. Vorlage kopieren; eine Aussage pro Datei, `id` = Dateiname.
2. Den wörtlichen Beleg aus dem Rohauszug übernehmen und verlinken. Wortlaut nicht glätten.
3. Prüfen: Was sagt die Quelle wirklich? Stichprobe, Methode, Datum und Interessen
   in „Prüfung“ und „Grenzen“ festhalten.
4. Eine „sichere Formulierung“ schreiben, die keine Kausalität oder Allgemeingültigkeit erfindet.
5. `python -I _tools/index.py` ausführen, den Linkgraphen neu bauen
   ([Prüfung und Pflege](../CONTEXT.md#prüfung-und-pflege)), dann `python -I _tools/check.py`.

## Outputs

- `<id>.md`: Claim mit Behauptung, Beleg, Prüfung, sicherer Formulierung, Grenzen.
- `_index.md`: erzeugter Katalog.

## Check

`python -I _tools/check.py` muss bestehen; das Skript findet jedes Blockzitat im
Rohauszug der angegebenen Quelle. Eine Person prüft zusätzlich, ob die sichere
Formulierung nicht mehr behauptet als der Beleg.
