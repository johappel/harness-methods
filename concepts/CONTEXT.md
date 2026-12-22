# concepts – Das Wissen

Ein Job: Jede Kernidee einzeln erklären, anwendbar machen und begrenzen.

## Inputs

- Working (pro Konzept): die relevanten Claims und Quellennotizen, die im
  Frontmatter unter `quellen` stehen.
- Reference: `../_meta/schema.md`, `../_templates/concept.md`.
- Einstieg: [Konzeptübersicht](_index.md), [Landkarte](../CONTEXT.md).

Nicht laden: die übrigen Konzepte, alle Quellen oder den ganzen Workspace.

## Process

1. Vorlage nach `NN_slug.md` kopieren; `status: stub` erst nach Fertigstellung ersetzen.
2. Genau eine Idee in „Kurz gesagt“ formulieren. Sie muss aus den verlinkten
   Belegen folgen, ohne aus Korrelation Kausalität zu machen.
3. „So setzt man es um“ in konkrete, überprüfbare Schritte fassen.
4. „Wo es endet“ nennt mindestens eine Grenze, Fehlanwendung oder Evidenzlücke.
5. Zahlen nur als Link auf einen Claim nennen, nicht neu behaupten.
6. Geändert sich eine inhaltliche Abhängigkeit, die passende Zeile im
   [Beziehungsregister](../_meta/beziehungen.md) ergänzen oder korrigieren. Die
   „Verwandten Konzepte“ am Notizende bleiben reine Navigationshilfen.
7. `python -I _tools/index.py` ausführen, den Linkgraphen neu bauen
   ([Prüfung und Pflege](../CONTEXT.md#prüfung-und-pflege)), dann `python -I _tools/check.py`.

## Outputs

- `NN_slug.md`: Konzeptnotiz.
- `_index.md`: erzeugter Katalog.

## Check

`python -I _tools/check.py` muss bestehen. Danach liest eine Person drei neue
oder geänderte Konzepte: Ist die Kernidee klar, sind die Schritte brauchbar und
wird die Reichweite der Belege ehrlich dargestellt?
