---
type: pflege-ergebnis
id: 2026-12-22-icm-konformitaet-befunde-aus-dem-audit-beheben
status: umgesetzt
abgeschlossen: 2026-12-22
analyse: "../../01_analyse/output/2026-12-22-icm-konformitaet-befunde-aus-dem-audit-beheben.md"
geaenderte_dateien: ["CONTEXT.md", "_tools/check.py", "_pilot/_tools/uebersicht.py", "_pilot/UEBERSICHT.md", "_tools/CONTEXT.md", "_templates/CONTEXT.md", "_meta/CONTEXT.md", "sources/CONTEXT.md", "pflege/CONTEXT.md", "pflege/01_analyse/CONTEXT.md", "pflege/02_anwenden/CONTEXT.md", "AGENTS.md", "_pilot/Auftraege/_vorlage/01_verstehen/CONTEXT.md", "_pilot/Auftraege/_vorlage/02_bearbeiten/CONTEXT.md", "_pilot/Auftraege/_vorlage/03_abschluss/CONTEXT.md", "_meta/graph.jsonl", "_meta/viz.html", "log.md"]
---
# Pflegeergebnis: ICM-Konformität – Befunde aus dem Audit beheben

## Umsetzung

Delta der Revision 1 vollständig umgesetzt. Keine Konzepte, Claims, Quellen oder
Beziehungen geändert.

## Geänderte Dateien

Siehe `geaenderte_dateien` im Frontmatter.

## Ausgeführte Prüfungen

- `check.py` vor dem Neubau – erwartungsgemäß `fail` (Linkgraph veraltet).
- `links.py` mit Linkgraph – 459 Prüfungen, 0 Fehler.
- `viz.py`, `index.py`, `uebersicht.py` – gelaufen.
- `entscheidungen.py pruefen` und `check.py` nach dem Neubau – `pass`.

## Abweichungen und offene Punkte

- Keine Abweichung vom Delta.
- Kontextbudget nur teilweise entlastet; Abweichung in `pflege/CONTEXT.md` vermerkt.
- `blockiert` nur erklärt, nicht mit Folgefällen verknüpft.
- Beim Umsetzen gesehen, nicht im Delta: `CONTEXT.md` nennt für die Freigabe noch
  den Abschnitt `## Freigabe`, maßgeblich ist das Entscheidungsblatt.
