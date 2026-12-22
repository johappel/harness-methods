---
typ: "pflege-entscheidung"
id: "2026-12-21-pruefkonfiguration-links-py-befunde-im-gate"
status: "blockiert"
revision: "1"
vorschlag: "../01_analyse/output/2026-12-21-pruefkonfiguration-links-py-befunde-im-gate.md"
vorschlag_sha256: "579e0b4781376c06d8f8a7d9063e5dfd206f81ba7eaf567991f5b9c35dae3936"
aktualisiert: "2026-12-22"
entschieden_von: "Joachim"
entschieden_am: "2026-12-21"
freigegeben_fuer_revision: "1"
erledigt_am: "2026-12-22"
erledigt_von: "Joachim"
erledigt_grund: "Pilot-Verweis korrigiert; die Eingaben-Prüfung läuft im Gate."
erledigt_durch: ""
---
# Freigabe: Prüfkonfiguration – links.py-Befunde im Gate

## Kurzfassung

`check.py` prüft nur Markdown-Links, `links.py` zusätzlich die Eingaben in den CONTEXT-Dateien.
Deshalb besteht das Gate, obwohl drei Eingaben im Pilot fehlen. Vorgeschlagen: Die
Eingaben-Prüfung läuft im Gate, Vorlagen unter `_vorlage/` werden als Vorlage erkannt, und
die drei Pilotstellen werden nur nach Freigabe des Nutzers korrigiert. Die Pilotdateien
gehören dem Nutzer.

## Prüfstand

[Vorschlag mit Einordnung, Delta und Risiko](../01_analyse/output/2026-12-21-pruefkonfiguration-links-py-befunde-im-gate.md)

## Entscheidungsoptionen

- **A – Genehmigen:** Das vorgeschlagene Delta in dieser Revision umsetzen; danach Prüfung und Nachkontrolle.
- **B – Ablehnen:** Keine Änderung am Bestand; den Fall als abgelehnt schließen.
- **C – Frage stellen:** Frage und Antwort im Verlauf festhalten; bei geändertem Vorschlag neue Revision vorlegen und erneut fragen.

## Verlauf

- 2026-12-21: Vorschlag Revision 1 vorgelegt; wartet auf Freigabe.
- 2026-12-21 — Freigabe (Joachim), Revision 1
- 2026-12-21 — Anwendung gestartet, Revision 1
- 2026-12-21 — blockiert (Nachkontrolle): check.py schlägt fehl (siehe _meta/check.md)
- 2026-12-22 — Erledigt (Joachim): Pilot-Verweis korrigiert; die Eingaben-Prüfung läuft im Gate.

## Offene Rückfrage
