---
type: pflege-ergebnis
id: 2026-12-21-pruefkonfiguration-links-py-befunde-im-gate
status: blockiert
abgeschlossen: 2026-12-21
analyse: "../../01_analyse/output/2026-12-21-pruefkonfiguration-links-py-befunde-im-gate.md"
---
# Pflegeergebnis: Prüfkonfiguration – links.py-Befunde im Gate

## Umsetzung

Freigabe: Joachim, 2026-12-21, Revision 1. Umgesetzt im Werkzeug:
- `_tools/check.py`: Neue Prüfung `check_inputs()` führt `links.py` mit den Skip-Optionen des
  Prüfpfads aus; jeder Befund lässt das Gate fehlschlagen.
- `_tools/links.py`: Eingaben in Dateien unter einem `_vorlage/`-Ordner werden nicht geprüft;
  Markdown-Links dort schon.

Abweichung (gleiche Ursache wie bei den anderen Vorgängen): Die Werkzeugänderungen wurden vor
dem Start der Stufe 02 vorgenommen und sind nicht im Manifest-Vergleich erfasst.

Blockiert durch einen Fehler des Prüfpfads, nicht durch den Pilot: Das Gate meldete
`_pilot/Auftraege/20261220-llm-wiki-abgleich/02_bearbeiten/CONTEXT.md` mit der Eingabe
`01_verstehen/check.md`. Die Datei existiert, der Pfad war nur relativ falsch: Er muss von
`02_bearbeiten/` aus `../01_verstehen/check.md` lauten. Der Nutzer hat diesen Verweis umgebogen
(Zeile 6 der Pilotdatei); danach bestehen `check.py` (PASS, 0 Fehler) und `links.py` (0 defekte
Verweise). Der Vorgang bleibt im Zustand `blockiert`, weil der Übergang blockiert → in Anwendung
nicht vorgesehen ist; die Ursache ist behoben.

## Geänderte Dateien

- `_tools/check.py` – `check_inputs()`, Importe
- `_tools/links.py` – Vorlagen-Ausnahme für Eingaben
- `_meta/check.md`, `_meta/entscheidungen.md` – neu erzeugt

## Ausgeführte Prüfungen

- `python -I _tools/check.py` – zuerst FAIL (Pfadfehler im Verweis), nach Umbiegen PASS
- `python -I _tools/entscheidungen.py pruefen` – PASS

## Abweichungen und offene Punkte

- Offen: Der Zustand `blockiert` kann nach Behebung nicht zurück in `in_anwendung`. Ein Übergang
  dafür ist ein eigener Vorgang.
