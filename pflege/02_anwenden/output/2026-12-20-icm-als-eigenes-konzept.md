---
type: pflege-ergebnis
id: 2026-12-20-icm-als-eigenes-konzept
status: umgesetzt
abgeschlossen: 2026-12-20
analyse: "../../01_analyse/output/2026-12-20-icm-als-eigenes-konzept.md"
---
# Pflegeergebnis: ICM als eigenes Konzept

## Umsetzung

Das freigegebene Delta wurde umgesetzt: neue Quelle `icm-paper` mit Rohauszug
und Quellennotiz, vier neue Claims, Konzept
`concepts/16_interpretable-context-methodology.md` (ID
`interpretable-context-methodology`, Cluster `arbeitsweise`), fünf neue
Beziehungszeilen, Navigationsanpassungen in `CONTEXT.md` und Konzept 14 sowie
zwei Darstellungseinträge in `_tools/index.py`. Kataloge, Linkgraph,
Visualisierungen und Vorschauen wurden neu gebaut. Die Freigabe durch den
getrennten Prüf-Agenten `pruefer` vom 2026-12-20 lag vor der Umsetzung vor.

Die drei Auflagen aus der Freigabe wurden so erfüllt:

1. **Alle fünf Prinzipien im Rohauszug:** Unter `design-principles` stehen
   jetzt alle fünf Gestaltungsprinzipien wörtlich (One stage, one job; Plain
   text as the interface; Layered context loading; Every output is an edit
   surface; Configure the factory, not the product).
2. **Delegation nicht ausgeschlossen:** Konzept 16 sagt ausdrücklich, dass
   auch delegierte Subaufgaben ihren Kontext aus derselben Ordnerstruktur
   beziehen; der Unterschied zu Konzept 15 liegt in der dateibasierten,
   sequenziellen Stufenorchestrierung, nicht in einem Verbot von Delegation.
   Die Einleitung des Papers ist dafür im Rohauszug unter `delegation`
   aufgenommen und in `icm-methode` belegt.
3. **Evidenz und Grenzen attributiert:** Grenzen- und Evidenzaussagen in
   Konzept 16 sind als Aussagen der Autoren formuliert („Die Autoren grenzen …
   ein“, „Die Autoren berichten …“); die Zahl der fünf Schichten ist direkt an
   den Claim `icm-stufenvertrag` angebunden.

Zusätzlich ist der Hinweis zur Fassung in der Quellennotiz festgehalten: Die
ausgewertete HTML-Fassung v2 führt ICM und „Agent Architecture“, während die
arXiv-Metadatenseite MWP und „Agentic Architecture“ nennt.

## Geänderte Dateien

- `sources/raw/icm-paper.md` – neu: wörtlicher Rohauszug mit sechs Ankern
  (`abstract`, `delegation`, `design-principles`, `architecture`, `grenzen`,
  `evidenz`).
- `sources/icm-paper.md` – neu: Quellennotiz.
- `claims/icm-methode.md`, `claims/icm-stufenvertrag.md`,
  `claims/icm-grenzen.md`, `claims/icm-evidenz.md` – neu.
- `concepts/16_interpretable-context-methodology.md` – neu.
- `_meta/beziehungen.md` – fünf Zeilen angehängt; bestehende unverändert.
- `CONTEXT.md` – Konzeptzahl auf 16, Beziehungszahl auf 48 aktualisiert; ein
  Routenverweis in „Team einführen“.
- `concepts/14_graph-orchestrierung.md` – Link in der Tabellenüberschrift auf
  16 und Navigationslink in „Verwandte Konzepte“ ergänzt.
- `_tools/index.py` – `interpretable-context-methodology` in `NODE_LABELS` und
  `NODE_CENTERS` ergänzt; sonst unverändert.
- `_meta/graph.jsonl`, `_meta/viz.html`, `concepts/_index.md`,
  `sources/_index.md`, `claims/_index.md`, `_meta/beziehungen.html`,
  `_meta/beziehungen.svg`, `_meta/check.md` – mit den vorgesehenen Werkzeugen
  neu gebaut.
- `_meta/beziehungen-vorschau.png`, `_meta/viz-vorschau.png` – aus den final
  gebauten HTML-Dateien per Chrome headless neu erzeugt; visuell geprüft
  (16 Konzepte, 48 Beziehungen, Knoten 16; Linkgraph mit 16 Konzeptknoten).
- `log.md` – Eintrag zu diesem Pflegefall ergänzt.
- `pflege/anfragen/2026-12-20-icm-als-eigenes-konzept.md`,
  `pflege/01_analyse/output/2026-12-20-icm-als-eigenes-konzept.md`,
  `pflege/02_anwenden/output/2026-12-20-icm-als-eigenes-konzept.md` –
  Pflegefall, Analyse mit Freigabe, dieses Ergebnis.

## Ausgeführte Prüfungen

- `python -I _tools/links.py --skip sources --skip claims --skip _meta --skip pflege --graph _meta/graph.jsonl` – 24 files, 328 links and inputs checked, 0 broken.
- `python -I _tools/viz.py _meta/graph.jsonl -o _meta/viz.html` – wrote viz.html: 16 nodes, 78 edges.
- `python -I _tools/index.py` – `sources/_index.md`, `claims/_index.md`,
  `concepts/_index.md`, `_meta/beziehungen.svg`, `_meta/beziehungen.html`
  geschrieben (16 Konzepte, 48 Beziehungen).
- `python -I _tools/check.py` – **PASS**: 50 veröffentlichte Notizen, 53
  Blockzitate, 48 typisierte Beziehungen, 16 Konzeptknoten im Linkgraphen,
  0 Fehler. Der Bericht `_meta/check.md` beginnt mit `pass`.
- Interaktionstest der Beziehungsgrafik im Headless-Browser: Knoten
  `interpretable-context-methodology` auswählbar, Panel zeigt fünf Beziehungen;
  die erste neue Kante ist auswählbar.

## Abweichungen und offene Punkte

- Keine inhaltliche Abweichung vom freigegebenen Delta. Die drei Auflagen aus
  der Freigabe sind erfüllt (siehe Umsetzung).
- **Abschließende Nachkontrolle (2026-12-20, Prüf-Agent `pruefer`): PASS.**
  Alle freigegebenen Dateien sind vorhanden, es wurde keine unfreigegebene
  Änderung festgestellt; die drei Auflagen sind erfüllt. `_meta/check.md`
  beginnt mit `pass` (50 Notizen, 53 Blockzitate, 48 Beziehungen,
  16 Konzeptknoten, 0 Fehler). Beide Vorschauen wurden visuell geprüft und
  zeigen den neuen Knoten sowie 16 Konzepte/48 Beziehungen. Daraufhin wurden
  der Log-Eintrag ergänzt und dieses Ergebnis auf `umgesetzt` gesetzt.
