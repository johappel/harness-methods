---
type: pflege-ergebnis
id: <id>
status: umgesetzt
abgeschlossen: YYYY-MM-DD
analyse: "../../01_analyse/output/<id>.md"
geaenderte_dateien: ["<Pfad>"]
---
# Pflegeergebnis: <Titel>

## Umsetzung

<Was wurde gemäß Freigabe geändert? Bei Abweichung: warum und mit welcher Folge.>

## Geänderte Dateien

Alle angelegten oder geänderten Dateien stehen im Frontmatter unter `geaenderte_dateien`
(JSON-Liste). Die Liste gleicht die Nachkontrolle mit dem Delta und dem Manifest ab.

- `<Pfad>` – <Aktion>

## Ausgeführte Prüfungen

- `python -I _tools/links.py ...` – <Ergebnis>
- `python -I _tools/viz.py ...` – <Ergebnis>
- `python -I _tools/index.py` – <Ergebnis>
- `python -I _tools/check.py` – <Ergebnis>

## Abweichungen und offene Punkte

<Keine, oder präzise benennen. Ein blockierter Vorgang trägt status: blockiert.>
