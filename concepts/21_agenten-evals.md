---
type: concept
id: agenten-evals
titel: "21 Agenten-Evals – Änderungen am Setup messen"
cluster: qualitaet
reife: aufkommend
beleglage: begrenzt
status: aktuell
aktualisiert: 2026-12-22
quellen: [anthropic-agent-evals]
---
# 21 Agenten-Evals – Änderungen am Setup messen

> **Kurz gesagt:** Wer Modell, Regeln oder Skills ändert, prüft mit wiederholbaren Aufgaben, ob der Agent noch kann, was er vorher konnte.

## Worum es geht

Tests prüfen den erzeugten Code. Evals prüfen das System, das ihn erzeugt. Ohne sie bleibt eine Verschlechterung nach einem Modell- oder Regelwechsel ein Bauchgefühl.

## So setzt man es um

1. Einen kleinen Aufgabensatz aus echten Fehlern sammeln ([Claim](../claims/evals-start-aus-fehlern.md)).
2. Jeden Versuch in einer sauberen Umgebung starten und das Ergebnis bewerten, nicht nur die Aussage des Agenten.
3. Gelöste Aufgaben als Regressions-Satz bei jeder Setup-Änderung laufen lassen ([Claim](../claims/evals-regression.md)).
4. Als Guard: Die Änderung nur übernehmen, wenn der Regressions-Satz besteht. Diese Kopplung ist eine eigene Ableitung.
5. Transkripte fehlgeschlagener Läufe lesen.

## Wo es endet

Ein grüner Satz sagt nur etwas über seine Aufgaben. Evals ersetzen weder Produktionsbeobachtung noch menschliche Bewertung und brauchen selbst Pflege. Die Belege stammen von einem Anbieter.

## Belege und Verbindungen

- [Claim: Start aus Fehlern](../claims/evals-start-aus-fehlern.md) · [Claim: Regression](../claims/evals-regression.md)
- [Quelle: Anthropic](../sources/anthropic-agent-evals.md)
- [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [18 Skills-as-Folders](18_skills-as-folders.md) · [13 Wirkung statt Output](13_wirkung-statt-output.md)
