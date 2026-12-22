---
type: pflege-ergebnis
id: 2026-12-21-offene-punkte-als-vorgaenge-mit-status-beim-sitz
status: umgesetzt
abgeschlossen: 2026-12-21
analyse: "../../01_analyse/output/2026-12-21-offene-punkte-als-vorgaenge-mit-status-beim-sitz.md"
---
# Pflegeergebnis: Offene Punkte als Vorgänge mit Status beim Sitzungsstart

## Umsetzung

Freigabe: Joachim, 2026-12-21, Revision 1. Umgesetzt:
- `_tools/entscheidungen.py`, Funktion `render_overview`: Die Übersicht zeigt alle Vorgänge,
  die nicht umgesetzt oder abgelehnt sind (Freigabe ausstehend, Rückfrage offen, freigegeben,
  in Anwendung, blockiert). Anfragen ohne Entscheidungsblatt erscheinen unter „Analyse ausstehend“.
- `pflege/CONTEXT.md`, „Wann ein Pflegefall?“: Befunde, Lücken und Architektur- oder
  Prüfkonfigurationsprobleme werden als Pflegefall angelegt.
- `AGENTS.md` bleibt unverändert; der Verweis auf die Übersicht gilt weiterhin.

Abweichung: Die Änderung an `render_overview` wurde vor dem Start der Stufe 02 vorgenommen
und ist daher nicht im Manifest-Vergleich erfasst (gleiche Ursache wie beim ersten Vorgang).

## Geänderte Dateien

- `_tools/entscheidungen.py` – `render_overview`
- `pflege/CONTEXT.md` – „Wann ein Pflegefall?“
- `_meta/entscheidungen.md` – neu erzeugt

## Ausgeführte Prüfungen

- `python -I _tools/entscheidungen.py liste` – erzeugt, Abschnitte geprüft
- `python -I _tools/entscheidungen.py pruefen` – PASS
- `python -I _tools/check.py` – PASS
- `python -I _tools/entscheidungen.py nachkontrolle 2026-12-21-offene-punkte-als-vorgaenge-mit-status-beim-sitz` – siehe Log

## Abweichungen und offene Punkte

- Keine inhaltlichen Abweichungen vom Delta. Der Vorschlag, keinen Zustand `offen` einzuführen, ist umgesetzt.
