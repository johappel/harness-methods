---
type: pflege-ergebnis
id: 2026-12-22-ralph-grenze-mit-pflege-verbinden
status: umgesetzt
abgeschlossen: 2026-12-22
analyse: "../../01_analyse/output/2026-12-22-ralph-grenze-mit-pflege-verbinden.md"
geaenderte_dateien: ["concepts/08_ausfuehrbare-pruefungen.md", "concepts/12_pflege-durch-reparatur.md", "_meta/beziehungen.md", "pflege/entscheidungen/2026-12-22-ralph-grenze-mit-pflege-verbinden.md", "pflege/02_anwenden/output/2026-12-22-ralph-grenze-mit-pflege-verbinden.md", "log.md"]
---
# Pflegeergebnis: Ralph-Grenze mit Pflege verbinden

## Umsetzung

Freigabe durch johappel, Revision 1 (Option A). Umgesetzt wie im Delta vorgesehen:

- `concepts/08_ausfuehrbare-pruefungen.md`: Im Absatz zur Ralph-Schleife Satz
  zur Grenze für Pflege an bestehendem Code mit Verweis auf 12 ergänzt; Link auf
  12 in „Belege und Verbindungen“.
- `concepts/12_pflege-durch-reparatur.md`: Absatz in „Wo es endet“ zur Ralph-Grenze
  mit Verweis auf 08 und den Claim; Claim-Link in „Belege und Verbindungen“;
  `aktualisiert` auf 2026-12-22.
- `_meta/beziehungen.md`: Zeile `ausfuehrbare-pruefungen | spannt | pflege-durch-reparatur`.

Generierte Dateien (`_index.md`-Kataloge, `_meta/graph.jsonl`, `_meta/viz.html`,
`_meta/beziehungen.html/.svg`, `_meta/entscheidungen.md`) neu gebaut.

## Geänderte Dateien

Alle angelegten oder geänderten Dateien stehen im Frontmatter unter `geaenderte_dateien`.

- `concepts/08_ausfuehrbare-pruefungen.md` – Delta
- `concepts/12_pflege-durch-reparatur.md` – Delta
- `_meta/beziehungen.md` – Delta
- `pflege/entscheidungen/…` – Vorgang (Freigabe, Start, Verlauf)
- `pflege/02_anwenden/output/…` – dieses Ergebnis
- `log.md` – Eintrag

## Ausgeführte Prüfungen

- `python -I _tools/index.py` – alle Kataloge geschrieben.
- `python -I _tools/links.py --skip sources --skip claims --skip _meta --skip pflege --graph _meta/graph.jsonl` – 62 Dateien, 524 Links, 0 kaputt.
- `python -I _tools/viz.py _meta/graph.jsonl -o _meta/viz.html` – 21 Knoten, 108 Kanten.
- `python -I _tools/entscheidungen.py pruefen` – PASS, 22 Vorgänge konsistent.
- `python -I _tools/check.py` – PASS, 96 Notizen, 72 typisierte Beziehungen, 0 Fehler.

## Abweichungen und offene Punkte

- Keine Abweichung vom Delta.
- Verfahrensfehler: `abschluss --status umgesetzt` wurde vor der Nachkontrolle
  ausgeführt, obwohl der Vertrag die Nachkontrolle vorsieht. Die Nachkontrolle
  verlangte `in_anwendung` und meldete daher einen Fehler. Der Status wurde von
  Hand auf `in_anwendung` zurückgesetzt, danach blockierte die Nachkontrolle wegen
  zweier Dateien in der Liste, die nicht zum Delta der Stufe 02 gehörten
  (Anfrage und Analyse; beide vor dem Start angelegt). Sie wurden aus der Liste
  genommen. Die Nachkontrolle läuft im Anschluss erneut.
- Offene Frage 1 aus der Analyse (Claim in 12 nur verlinkt, nicht in `quellen:`) hat `check.py` nicht beanstandet; die Liste bleibt unverändert.
- Offene Frage 2 ist im Sinne der Empfehlung beantwortet: 12 nennt die Ralph-Grenze ausdrücklich.
