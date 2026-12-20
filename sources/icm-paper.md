---
type: source
key: icm-paper
titel: "Interpretable Context Methodology: Folder Structure as Agent Architecture"
urheber: "Jake Van Clief, David McDermott"
datum: "2026-03"
quelle: https://arxiv.org/abs/2603.16021
quelle_typ: preprint
status: geprueft
abgerufen: 2026-12-20
roh: raw/icm-paper.md
---
# Interpretable Context Methodology – Ordnerstruktur als Agenten-Architektur

## Was die Quelle ist

Ein arXiv-Preprint (v2 vom 18. März 2026; 28 Seiten, 5 Abbildungen, 2 Tabellen,
54 Literaturverweise) von Jake Van Clief und David McDermott (Eduba,
University of Edinburgh). Er beschreibt die Interpretable Context Methodology
(ICM) als Methode zur Orchestrierung von KI-Agenten-Workflows mit
Ordnerstruktur, Markdown-Dateien und lokalen Skripten. Genutzt wird der
[Rohauszug](raw/icm-paper.md).

## Kernaussagen

- ICM ersetzt Framework-Orchestrierung durch Dateisystemstruktur: nummerierte
  Ordner sind Stufen, Markdown-Dateien tragen Prompts und Kontext, lokale
  Skripte erledigen mechanische Arbeit ([abstract](raw/icm-paper.md#abstract)).
- Fünf Gestaltungsprinzipien: eine Stufe pro Aufgabe, Klartext als Schnittstelle,
  geschichtetes Laden von Kontext, jeder Output als Bearbeitungsfläche, die
  Fabrik statt des Produkts konfigurieren
  ([design-principles](raw/icm-paper.md#design-principles)).
- Ein Stufenvertrag (`CONTEXT.md`) benennt Inputs, Prozess und Outputs; die
  Nummerierung ordnet die Stufen, der Output-Ordner ist die Übergabe an die
  nächste Stufe ([architecture](raw/icm-paper.md#architecture)). Auch delegierte
  Subaufgaben beziehen ihren Kontext aus derselben Ordnerstruktur
  ([delegation](raw/icm-paper.md#delegation)).
- Die Methode passt laut den Autoren für sequenzielle, wiederholbare und
  menschlich geprüfte Workflows; Echtzeit-Mehr-Agenten-Kollaboration, hohe
  Nebenläufigkeit und komplexe automatische Verzweigung gehören nicht zu ihrem
  Anwendungsbereich ([grenzen](raw/icm-paper.md#grenzen)).
- Die Evidenz ist begrenzt: keine kontrollierte Vergleichsstudie,
  selbstberichtete Erfahrungen aus einer selbstgewählten Community, Tests mit
  einer einzigen Modellfamilie
  ([evidenz](raw/icm-paper.md#evidenz)).

## Wo sie endet

Ein Preprint, kein Peer-Review-Nachweis von Wirksamkeit. Die Arbeit berichtet
Implementierungen und frühe Praktikererfahrungen; sie liefert keine
kontrollierten Vergleichsdaten zur Ausgabequalität und prüfte nur eine
Modellfamilie. Die Mehrheit der Nutzung liegt in der Content-Produktion. Die
Einordnung, dass ICM die Methode dieses Bundles ist, ist eine Einordnung des
Bestands, kein Zitat der Quelle.

Die arXiv-Metadatenseite nennt in ihrem Abstract abweichend „Model Workspace
Protocol (MWP)“ und „Agentic Architecture“; die hier ausgewertete HTML-Fassung
v2 führt „Interpretable Context Methodology (ICM)“ und „Agent Architecture“
und ist für Titel, Rohauszug und Zitate maßgeblich.

## Verwandte Konzepte

- [16 Interpretable Context Methodology (ICM)](../concepts/16_interpretable-context-methodology.md)
- [14 Graph-Orchestrierung](../concepts/14_graph-orchestrierung.md)
- [03 Kontext-Kuratierung](../concepts/03_kontext-kuratierung.md)
- [04 Repository als Gedächtnis](../concepts/04_repo-als-gedaechtnis.md)
- [11 Menschliche Verantwortung](../concepts/11_menschliche-verantwortung.md)
