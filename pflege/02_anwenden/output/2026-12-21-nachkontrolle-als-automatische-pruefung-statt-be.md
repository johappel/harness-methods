---
type: pflege-ergebnis
id: 2026-12-21-nachkontrolle-als-automatische-pruefung-statt-be
status: umgesetzt
abgeschlossen: 2026-12-21
analyse: "../../01_analyse/output/2026-12-21-nachkontrolle-als-automatische-pruefung-statt-be.md"
---
# Pflegeergebnis: Nachkontrolle als automatische Prüfung statt Bestätigung

## Umsetzung

Freigabe: Joachim, 2026-12-21, Revision 1. Umgesetzt:
- `_tools/entscheidungen.py`: Beim Start der Stufe 02 wird ein Manifest mit Hashes aller
  Workspace-Dateien geschrieben (`pflege/02_anwenden/output/<id>.manifest.json`). Neuer Befehl
  `nachkontrolle <id>`: vergleicht geänderte Dateien mit dem Delta der Analyse, führt
  `check.py` und `pruefen` aus und schließt bei Erfolg als `umgesetzt`, sonst `blockiert`
  mit Grund.
- `pflege/CONTEXT.md`, Schritt 6: Nachkontrolle ist automatisch, ohne menschlichen Vermerk.
- `pflege/02_anwenden/CONTEXT.md`, Abschnitt Check: entsprechend angepasst.

Abweichung (Henne-Ei-Fall beim ersten Lauf): Die Änderung an `_tools/entscheidungen.py`
wurde vor dem Manifest-Start vorgenommen. Sie gehört zum Delta, wird aber vom Vergleich
dieses ersten Laufs nicht erfasst. Ab dem nächsten Vorgang gilt der volle Vergleich.

## Geänderte Dateien

- `_tools/entscheidungen.py` – Manifest, Delta-Abgleich, Befehl `nachkontrolle`
- `pflege/CONTEXT.md` – Schritt 6
- `pflege/02_anwenden/CONTEXT.md` – Abschnitt Check
- `_meta/entscheidungen.md`, `_meta/check.md` – neu erzeugt

## Ausgeführte Prüfungen

- `python -I _tools/entscheidungen.py pruefen` – PASS
- `python -I _tools/check.py` – PASS
- `python -I _tools/entscheidungen.py nachkontrolle 2026-12-21-nachkontrolle-als-automatische-pruefung-statt-be` – Ergebnis im Log

## Abweichungen und offene Punkte

- Die Offene Frage zum Vergleich (Manifest oder Git-Diff) ist mit Option 1 (Manifest) entschieden.
- `pflege/02_anwenden/CONTEXT.md`, Process Schritt 6, nennt weiterhin den manuellen Befehl
  `abschluss`. Er ist als Alternative zu `nachkontrolle` noch gültig; der Vertrag sollte beim
  nächsten Vorgang darauf hinweisen.
- Die beiden abgeschlossenen Fälle bleiben unverändert; ihre Fließtext-Vermerke zur Nachkontrolle
  sind historisch.
