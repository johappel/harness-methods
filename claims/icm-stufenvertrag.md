---
type: claim
id: icm-stufenvertrag
titel: "ICM gliedert den Kontext in fünf Schichten, begrenzt ihn je Stufe über einen Stufenvertrag und macht jeden Zwischenstand zur bearbeitbaren Datei"
status: geprueft
geprueft: 2026-12-20
beleglage: begrenzt
quellen: [icm-paper]
---
# ICM begrenzt den Kontext je Stufe über einen Stufenvertrag

## Behauptung

ICM gliedert den Kontext in fünf Schichten und begrenzt ihn je Stufe über einen
Stufenvertrag: Eine Inputs-Tabelle benennt genau die zu ladenden Dateien und
Abschnitte. Jeder Zwischenstand ist ein bearbeitbarer Output und wird zur
Eingabe der nächsten Stufe.

## Beleg

> An ICM workspace is a folder. Inside it, agents navigate a five-layer context hierarchy (Figure 1).

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#architecture)

> The numbering encodes execution order. The folder boundaries enforce separation of concerns. The output/ directories are the Layer 4 handoff points: the output of stage 01 becomes available as input to stage 02. If a human edits a file in 01_research/output/ before running stage 02, the agent picks up the edited version. The references/ directories and _config/ folder hold Layer 3 material: the stable knowledge and constraints that persist across runs.

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#architecture)

> Layer 2 is the control point of the entire system. Each stage contract includes an Inputs table that specifies exactly which files from Layers 3 and 4 the agent should load, and which sections of those files are relevant. Larger reference collections can include their own routing files, a CONTEXT.md within a configuration or design system folder, that help agents navigate to the right content within the collection. This is the routing pattern from Layer 1 applied recursively within Layer 3. Without this scoping mechanism, an agent would either load everything in the workspace or rely on its own judgment about what matters. The Inputs table makes the selection explicit, editable, and auditable.

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#architecture)

> Every output is an edit surface. The intermediate output of each stage is a file a human can open, read, edit, and save before the next stage runs. This implements Horvitz’s mixed-initiative principles and Shneiderman’s direct manipulation paradigm: the human works with visible, manipulable objects, and the system picks up whatever the human left there.

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#design-principles)

## Prüfung

Am 2026-12-20 gegen den Rohauszug der HTML-Fassung v2 geprüft. Der
Architektur-Abschnitt nennt die fünfschichtige Kontexthierarchie, die
Inputs-Tabelle des Stufenvertrags, die Output-Ordner als Übergabe und die
Nummerierung als Ausführungsreihenfolge. Das Gestaltungsprinzip „Every output
is an edit surface“ nennt den Zwischenstand ausdrücklich eine bearbeitbare
Datei.

## Sichere Formulierung

„Laut Van Clief und McDermott organisiert ICM den Kontext in fünf Schichten.
Jeder Stufenvertrag benennt über eine Inputs-Tabelle genau, welche Dateien und
Abschnitte eine Stufe lesen soll; der Output einer Stufe ist die Übergabe an
die nächste und zugleich eine Datei, die ein Mensch vor dem Weiterlauf lesen
und bearbeiten kann.“

## Grenzen

Die Aussage ist die Beschreibung der Methode durch ihre Autoren in einem
Preprint. Ob die Schichtung die Ausgabequalität messbar verbessert, ist nach
deren eigener Einschätzung nicht kontrolliert untersucht; die Aussage belegt
keine Wirkung und keine Modellunabhängigkeit.
