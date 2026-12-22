---
typ: "pflege-entscheidung"
id: "2026-12-21-nachkontrolle-als-automatische-pruefung-statt-be"
status: "umgesetzt"
revision: "1"
vorschlag: "../01_analyse/output/2026-12-21-nachkontrolle-als-automatische-pruefung-statt-be.md"
vorschlag_sha256: "39594205fbbbeaf8a703a40ac05df23740dd1c7923946336aebf3d11ca22503d"
aktualisiert: "2026-12-21"
entschieden_von: "Joachim"
entschieden_am: "2026-12-21"
freigegeben_fuer_revision: "1"
---
# Freigabe: Nachkontrolle als automatische Prüfung statt Bestätigung

## Kurzfassung

Nachkontrolle wird eine automatische Prüfung: Die geänderten Dateien werden mit dem
freigegebenen Delta verglichen, und `check.py` sowie `entscheidungen.py pruefen` müssen
bestehen. Ein Befehl `nachkontrolle` setzt bei Erfolg `umgesetzt`, sonst `blockiert` mit
Grund. Kein menschlicher Bestätigungsschritt; der Mensch greift nur bei Beanstandung ein.
Offen ist, wie das Delta verglichen wird: Manifest mit Hashes (Empfehlung) oder Git-Diff gegen
einen Freigabe-Commit. Die zwei abgeschlossenen Fälle bleiben unverändert.

## Prüfstand

[Vorschlag mit Einordnung, Delta und Risiko](../01_analyse/output/2026-12-21-nachkontrolle-als-automatische-pruefung-statt-be.md)

## Entscheidungsoptionen

- **A – Genehmigen:** Das vorgeschlagene Delta in dieser Revision umsetzen; danach Prüfung und Nachkontrolle.
- **B – Ablehnen:** Keine Änderung am Bestand; den Fall als abgelehnt schließen.
- **C – Frage stellen:** Frage und Antwort im Verlauf festhalten; bei geändertem Vorschlag neue Revision vorlegen und erneut fragen.

## Verlauf

- 2026-12-21: Vorschlag Revision 1 vorgelegt; wartet auf Freigabe.
- 2026-12-21 — Freigabe (Joachim), Revision 1
- 2026-12-21 — Anwendung gestartet, Revision 1
- 2026-12-21 — umgesetzt (Nachkontrolle)

## Offene Rückfrage
