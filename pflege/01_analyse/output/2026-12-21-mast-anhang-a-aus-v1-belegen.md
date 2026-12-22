---
type: pflege-analyse
id: 2026-12-21-mast-anhang-a-aus-v1-belegen
status: vorschlag
analysiert: 2026-12-21
auftrag: "../../anfragen/2026-12-21-mast-anhang-a-aus-v1-belegen.md"
---
# Pflegeanalyse: MAST Anhang A aus v1 belegen

## 1. Einordnung

**Änderung an einer bestehenden Quelle und einem bestehenden Claim, plus ein neuer Claim.**
Der Auftrag ist die Folgeaufgabe zum blockierten Fall
[Quellenaufnahme Agenten-Teams](../../entscheidungen/2026-12-21-quellenaufnahme-agenten-teams.md).
Dort wurde der Claim `mast-fehlermodi` auf die wörtlich belegten Aussagen aus v3 eingeschränkt.
Die Zählungen je Kategorie fehlten.

Die Zählungen stehen in der Fassung **arXiv 2503.13657v1** (17.03.2025) in Anhang A. Sie
werden deshalb nicht in den bestehenden Rohauszug aus v3 gemischt, sondern als eigener
Abschnitt mit Versionsangabe ergänzt. Ob v3 dieselben Zahlen hat, ist ungeprüft und bleibt
offen.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

- Der einzige Bezugspunkt ist die Quellennotiz `sources/mast-fehlertaxonomie.md`. Sie ist
  über ihren Rohauszug mit dem bestehenden Claim `mast-fehlermodi` verbunden.
- Der neue Claim verlinkt auf denselben Rohauszug, jedoch auf einen neuen Abschnitt.
- Keine Konzeptnotiz ist betroffen. Konzepte 14 und 15 bleiben unberührt.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Keine Zeile in `_meta/beziehungen.md` ist betroffen. Die Quelle und die Claims sind keine
Konzepte; es entstehen keine typisierten Beziehungen.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `sources/raw/mast-fehlertaxonomie.md` | ändern | Neuer Abschnitt `## anhang-a-v1` am Ende. Angabe der Fassung (arXiv 2503.13657v1, 17.03.2025), die drei Zählsätze wörtlich, die Überschriften A.1 bis A.3 wörtlich. Kein Modusname und kein Modus-Code. |
| `sources/mast-fehlertaxonomie.md` | ändern | Kernaussage zur Zählung: Die Zahlen 5/6/3 stehen in Anhang A der Fassung v1 und verweisen auf `#anhang-a-v1`. Grenzen: Die Zahlen sind für v3 nicht geprüft; in v1 erscheint der Code FM-3.3 zweimal. |
| `claims/mast-kategorien-v1.md` | neu | Behauptung: In Anhang A der ersten arXiv-Fassung (März 2025) sind den drei Kategorien fünf, sechs und drei Fehlermodi zugeordnet. Beleg: die drei Zählsätze, wörtlich, Rohauszug `#anhang-a-v1`. `beleglage: begrenzt`. |
| `claims/mast-fehlermodi.md` | ändern | Nur ein Verweisatz unter „Grenzen“: Die Zählungen je Kategorie in v1 stehen in `mast-kategorien-v1`. Die Aussage dieses Claims bleibt auf v3 beschränkt. |
| `pflege/02_anwenden/output/2026-12-21-mast-anhang-a-aus-v1-belegen.md` | neu | Ergebnisbericht nach Vorlage (erst in Stufe 02). |
| `log.md` | ändern | Eintrag für 2026-12-21 anhängen (erst in Stufe 02). |
| generierte Dateien | neu gebaut | `claims/_index.md`, `sources/_index.md`, `_meta/graph.jsonl`, `_meta/viz.html`, `_meta/check.md`, `_meta/entscheidungen.md` über `_tools/index.py` und `check.py`; nicht von Hand. |

Vorgesehene Textinhalte des neuen Claims:

- Titel: „MAST ordnet in Anhang A der Fassung v1 fünf, sechs und drei Fehlermodi den drei Kategorien zu“
- Behauptung wie oben; Sichere Formulierung: „In der ersten arXiv-Fassung von MAST (März 2025) ordnet Anhang A fünf, sechs und drei Fehlermodi den drei Kategorien zu.“
- Grenzen: nur v1; v3 ungeprüft; in v3 lauten die Kategorienamen anders (Abschnitt 4: „System Design Issues“); Modus-Codes nicht übernommen.

Nicht im Delta: Modusnamen, Modus-Codes, Kategorienamen in den Claims (nur im Rohauszug als
Überschriften), die MSEval- und Kappa-Claims, Konzepte 14 und 15, Beziehungsregister.

## 5. Beziehungsdelta

Keine. Keine Konzepte betroffen, keine Zeile im Register geändert.

## 6. Nicht ändern / offen

- **Vorbedingung vor Stufe 02:** Die drei Zählsätze und die drei Überschriften müssen gegen
  den Volltext arXiv 2503.13657v1, Anhang A, geprüft werden. Der Abruf erfolgte über einen
  Hilfsabruf, dessen Auszüge teils als Modellzusammenfassung markiert waren. Die Prüfung
  erfolgt durch einen Menschen oder einen getrennt benannten Prüf-Agenten, nicht durch den
  analysierenden Agenten. `check.py` prüft nur Blockzitate gegen den Rohauszug, nicht gegen
  die Quelle.
- **v3 offen:** Ob die Fassung v3 dieselben Zählungen und Kategorien hat, ist nicht geprüft.
  Diese Frage kann nur ein Blick in den v3-Anhang oder eine PDF-Fassung klären.
- **Lücke im Abruf:** In Anhang A v1 fehlen etwa 44 Zeichen im Eintrag FM-2.1 (A.2). Der
  Zählsatz und die Überschriften sind davon nicht betroffen. Die Modusbeschreibungen werden
  nicht übernommen.
- **Doppelter Code in v1:** Zwei Einträge in A.3 tragen den Code FM-3.3 („No or incomplete
  verification“ und „Incorrect verification“). Anhang D nennt für die erste Zeile FM-3.2. Der
  Code wird nicht übernommen; die Zählung 3 ist davon nicht berührt.
- **Abweichende Kategorienamen:** v1 nennt FC1 „Specification and System Design Failures“,
  v3 nennt FC1 „System Design Issues“. Eine Gleichsetzung ist nicht belegt und wird im
  Claim nicht vorgenommen.

## 7. Aufwand und Risiko

- **Umfang:** ein Rohauszugsabschnitt, eine Quellennotiz (zwei Stellen), ein neuer Claim,
  ein Verweissatz im bestehenden Claim, Generatoren, Ergebnisbericht, Log-Eintrag.
- **Betroffene Leserouten:** keine.
- **Prüfrisiko:** mittel. Die drei Zählsätze sind kurz und eindeutig; das Risiko liegt in der
  Herkunft aus einem Hilfsabruf. Die Volltextprüfung ist deshalb Vorbedingung.
- **Inhaltliches Risiko:** gering. Der Claim behauptet nur eine Zählung einer genannten
  Fassung.

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-21-mast-anhang-a-aus-v1-belegen.md`. Die Analyse ist die
angebotene Fassung; ihre Freigabe wird nicht in diesem Dokument eingetragen.
