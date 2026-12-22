---
typ: "pflege-entscheidung"
id: "2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen"
status: "blockiert"
revision: "1"
vorschlag: "../01_analyse/output/2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen.md"
vorschlag_sha256: "f4fca1eeb1bf00df0745f9edc969e8aadf525ae0cd46995a15e5045306327439"
aktualisiert: "2026-12-22"
entschieden_von: "Joachim"
entschieden_am: "2026-12-21"
freigegeben_fuer_revision: "1"
erledigt_am: "2026-12-22"
erledigt_von: "Joachim"
erledigt_grund: "Abschlussfall ist umgesetzt."
erledigt_durch: "2026-12-21-abschluss-manifest-scope-der-nachkontrolle"
---
# Freigabe: Manifest-Scope der Nachkontrolle eingrenzen

## Kurzfassung

Die Nachkontrolle erfasst heute jede fremde Änderung im Arbeitsbaum als Abweichung. Das hat
den Vorgang `mast-anhang-a-aus-v1-belegen` blockiert, obwohl sein Delta korrekt umgesetzt war.
Vorgeschlagen wird Option C: Die Stufe-02-Ausgabe erhält ein Feld `geaenderte_dateien`. Die
Nachkontrolle prüft dieses Feld gegen das Delta und das Manifest. Fremde Änderungen werden
gemeldet, blockieren aber nicht. Eine Wiederaufnahme blockierter Vorgänge ist nicht Teil dieses
Vorschlags. Die Änderung betrifft `_tools/entscheidungen.py`, `pflege/CONTEXT.md` und die
Vorlage für das Ergebnis.

## Prüfstand

[Vorschlag mit Delta, Optionen A/B/C und Risiko](../01_analyse/output/2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen.md)

## Entscheidungsoptionen

- **A – Genehmigen (Option C aus der Analyse):** Das Delta in Revision 1 umsetzen: Feld
  `geaenderte_dateien`, drei Regeln in der Nachkontrolle, Dokumentation und Vorlage. Vorher
  Probelauf auf einer Kopie des Arbeitsbaums.
- **B – Ablehnen:** Keine Änderung. Fremde Änderungen blockieren weiter.
- **C – Frage stellen:** Frage und Antwort im Verlauf festhalten. Mögliche Fragen: Soll stattdessen
  Option A aus der Analyse gelten (nur Delta-Dateien prüfen)? Soll die Wiederaufnahme
  blockierter Vorgänge in einem eigenen Vorgang behandelt werden?

## Verlauf

- 2026-12-21: Vorschlag Revision 1 vorgelegt; wartet auf Freigabe.
- 2026-12-21 — Freigabe (Joachim), Revision 1
- 2026-12-21 — Anwendung gestartet, Revision 1
- 2026-12-21 — blockiert (Nachkontrolle): Änderungen außerhalb des Deltas: pflege/01_analyse/output/2026-12-21-skills-as-folders-korrektur-der-nachkontrolle.md, pflege/anfragen/2026-12-21-skills-as-folders-korrektur-der-nachkontrolle.md, pflege/entscheidungen/2026-12-21-skills-as-folders-korrektur-der-nachkontrolle.md
- 2026-12-22 — Erledigt (Joachim) durch 2026-12-21-abschluss-manifest-scope-der-nachkontrolle: Abschlussfall ist umgesetzt.

## Offene Rückfrage
