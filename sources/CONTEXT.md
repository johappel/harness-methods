# sources – Quellen und Rohauszüge

Ein Job: Außenaussagen auffindbar und in ihrem Kontext prüfbar machen.

## Inputs

- Working (für jede neue Quelle): der abgerufene Originaltext; seine URL und sein Datum.
- Reference: `../_meta/schema.md`, `../_templates/source.md`, `../_templates/quelle-raw.md`.

Nicht laden: andere Quellen, Konzepte oder alte Rohauszüge.

## Process

1. Einen wörtlichen, gekürzten Auszug als `raw/<key>.md` nach der Rohvorlage anlegen.
   Nur die Stellen aufnehmen, die später belegt werden; Metadaten nicht als Zitat.
2. `source.md` nach der Vorlage ausfüllen: Was ist die Quelle, Kernaussagen, Grenzen.
3. Quelle und Auszug mit Konzepten verlinken. Keine Behauptung aus einer Quelle
   ableiten, die deren Grenzen unterschlägt.
4. `python -I _tools/index.py` ausführen, den Linkgraphen neu bauen
   ([Prüfung und Pflege](../CONTEXT.md#prüfung-und-pflege)), dann `python -I _tools/check.py`.

## Outputs

- `raw/<key>.md`: unveränderte Momentaufnahme des Auszugs.
- `<key>.md`: Quellennotiz mit Metadaten und Einordnung.
- `_index.md`: erzeugter Katalog.

## Check

`python -I _tools/check.py` muss bestehen. Zusätzlich liest eine Person zwei
Quellennotizen gegen den Rohauszug und prüft, ob Grenzen und Anbieterinteressen
nicht verwischt wurden.

## Ablage `raw/`

`raw/` enthält nur unveränderliche Rohauszüge; dieser Vertrag beschreibt den Ordner mit.
