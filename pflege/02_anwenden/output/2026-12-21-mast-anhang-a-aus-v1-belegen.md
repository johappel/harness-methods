---
type: pflege-ergebnis
id: 2026-12-21-mast-anhang-a-aus-v1-belegen
status: blockiert
abgeschlossen: 2026-12-21
analyse: "../../01_analyse/output/2026-12-21-mast-anhang-a-aus-v1-belegen.md"
---
# Pflegeergebnis: MAST Anhang A aus v1 belegen

## Umsetzung

Freigegeben als Revision 1 durch Joachim am 2026-12-21 (Option A). Vor der Umsetzung hat ein
getrennter Prüflauf die drei Zählsätze und die Überschriften A.1 bis A.3 gegen den Volltext
arXiv 2503.13657v1, Anhang A, geprüft. Alle drei Sätze stehen dort wörtlich; die
Überschriften stimmen überein.

Umgesetzt wurde das Delta ohne Abweichung:

- `sources/raw/mast-fehlertaxonomie.md`: neuer Abschnitt `anhang-a-v1` mit Versionsangabe,
  Überschriften und den drei Zählsätzen.
- `sources/mast-fehlertaxonomie.md`: Kernaussage verweist auf den v1-Abschnitt; Grenze
  ergänzt (Zählung für v3 nicht geprüft; FM-3.3 in v1 doppelt).
- `claims/mast-kategorien-v1.md`: neuer Claim (5, 6, 3 Fehlermodi je Kategorie, Fassung v1),
  `beleglage: begrenzt`.
- `claims/mast-fehlermodi.md`: ein Verweissatz unter „Grenzen“; Aussage bleibt auf v3
  beschränkt.
- Generierte Dateien (Kataloge, Graph, Visualisierung, Prüfbericht, Entscheidungsübersicht)
  neu gebaut, nicht von Hand.

## Nachkontrolle: blockiert

Die automatische Nachkontrolle hat den Fall auf `blockiert` gesetzt. Grund: Im Arbeitsbaum
sind während des Laufs drei untracked Dateien eines anderen Vorgangs entstanden, die nicht
zum Delta gehören: `pflege/anfragen/2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen.md`,
`pflege/01_analyse/output/2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen.md` und
`pflege/entscheidungen/2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen.md`. Der
Manifest-Vergleich erfasst den ganzen Arbeitsbaum. Diese Dateien wurden von diesem Lauf nicht
angelegt und nicht verändert.

Die inhaltlichen Änderungen dieses Falls entsprechen dem Delta. Die Prüfungen unten sind
bestanden. Der Fall kann mit der Nachkontrolle nicht erneut gestartet werden, weil `blockiert`
keinen Übergang zurück in `in_anwendung` erlaubt.

Der Abschluss wird im Folgefall [Nachkontrolle MAST Anhang A abschliessen](./2026-12-21-nachkontrolle-mast-anhang-a-abschliessen.md)
dokumentiert. Der Status dieses Falls bleibt `blockiert`.

## Ausgeführte Prüfungen

- `python -I _tools/links.py --skip ... --graph _meta/graph.jsonl` – 57 Dateien, 435 Verweise, 0 defekt
- `python -I _tools/viz.py _meta/graph.jsonl -o _meta/viz.html` – 36 Knoten, 109 Kanten
- `python -I _tools/index.py` – Kataloge und Entscheidungsübersicht neu gebaut
- `python -I _tools/check.py` – pass: 70 Notizen, 80 Blockzitate gegen Rohauszüge, 0 Fehler
- `python -I _tools/entscheidungen.py pruefen` – 12 Entscheidungen konsistent

## Abweichungen und offene Punkte

- Keine Abweichung vom freigegebenen Delta.
- Nicht geprüft: ob die Fassung v3 dieselben Zählungen und Kategorien hat. Die Aussage ist
  deshalb auf v1 beschränkt.
- Die Blockzitate prüft `check.py` nur gegen den Rohauszug; die Übereinstimmung mit dem
  Volltext ist durch den Prüflauf vom 2026-12-21 belegt, nicht durch das Skript.
- Der Vorgänger [Quellenaufnahme Agenten-Teams](../../entscheidungen/2026-12-21-quellenaufnahme-agenten-teams.md)
  bleibt `blockiert`; seine Abweichung ist durch diesen Fall gedeckt, aber der Fall selbst wird
  nicht wieder aufgenommen.
