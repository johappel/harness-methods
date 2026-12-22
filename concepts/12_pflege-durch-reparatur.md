---
type: concept
id: pflege-durch-reparatur
titel: "12 Pflege als Reparatur und Aufräumen – Nicht alles neu generieren"
cluster: pflege
reife: aufkommend
beleglage: begrenzt
status: aktuell
aktualisiert: 2026-12-22
quellen: [openai-harness, arxiv-issue-resolution, claude-code, spec-kit]
---
# 12 Pflege als Reparatur und Aufräumen – Nicht alles neu generieren

> **Kurz gesagt:** Bestehenden Code behandelt man als Vermögenswert mit Tests
> und Entscheidungen: gezielt reproduzieren, klein reparieren, aufräumen und
> nur bei klarem Nutzen ersetzen.

## Worum es geht

Die meisten Kosten entstehen nach der ersten Auslieferung. Ein Agent, der eine
Datei einfach neu generiert, kann gelernte Sonderfälle und stille Erwartungen
löschen. Forschung zur agentischen Bearbeitung von Software-Issues beschreibt
die Aufgabe als langfristig, iterativ und feedbackgetrieben
([Claim](../claims/agentische-wartung.md)). OpenAI wiederum beobachtet, dass
Agenten bestehende Muster – auch schlechte – kopieren und dass technische
Schulden kontinuierlich „abbezahlt“ werden müssen, statt in großen Wellen
aufzulaufen ([Quelle](../sources/openai-harness.md#kernaussagen)). Pflege heißt
deshalb: lokalisieren und gezielt ändern, wiederkehrende Drift erkennen und
beseitigen, nicht pauschal alles neu schreiben.

## So setzt man es um

1. **Fehler reproduzieren:** Symptom in einem fehlschlagenden Test oder einer
   reproduzierbaren Prüfung festhalten. Dann lokalisieren, die kleinste
   tragfähige Änderung machen und die Regression dauerhaft absichern.
2. **Mit Architektur und Spezifikation arbeiten:** ADRs, Domänengrenzen und
   vorhandene Tests sagen, was erhalten bleiben muss. Ersetzen statt reparieren
   ist vor allem für klar abgegrenzte Bausteine mit belastbarer
   Verhaltensbeschreibung sinnvoll.
3. **Technische Schulden klein halten:** Tote Codepfade, veraltete Dokumentation,
   ungeprüfte Abhängigkeiten und wiederkehrende Musterabweichungen regelmäßig in
   kleine, prüfbare Änderungen überführen. Eine Liste bekannter Schulden und
   klare Kriterien verhindern beliebige Aufräumwellen.
4. **Aus Fehlern Regeln machen:** Wiederholt gefundene Probleme in Linter,
   Tests, Vorlagen oder kurze Hinweise übersetzen, damit der nächste Agent den
   Fehler nicht erneut einbaut.

## Wo es endet

Tests können das gewünschte Verhalten nicht vollständig abbilden; eine
„erfolgreiche“ Reparatur kann stillschweigend anderes Verhalten ändern.
Kontinuierliches Aufräumen kann in Beschäftigungstherapie ausarten, wenn der
Nutzen nicht messbar ist. Der OpenAI-Bericht ist ein Einzelfall und beobachtet
noch nicht, wie Architekturkohärenz über Jahre gelingt
([Claim](../claims/harness-einzelfall.md)). Manchmal ist eine Neuentwicklung
eines kleinen, isolierten Moduls tatsächlich günstiger und sicherer.

Eine Dauerschleife mit festem Auftrag ist für bestehenden Code laut Urheber nicht
vorgesehen; er rät dort ausdrücklich ab ([Claim](../claims/ralph-grenze-bestandscode.md)).
Auf bestehendem Code gilt deshalb die gezielte Reparatur aus Abschnitt 1 statt einer
offenen Schleife. Die Ralph-Schleife in [08](08_ausfuehrbare-pruefungen.md) ist für
Neuprojekte gedacht.

## Belege und Verbindungen

- [Claim: Agentische Wartung](../claims/agentische-wartung.md) · [Claim: OpenAI-Harness-Bericht als Einzelfall](../claims/harness-einzelfall.md) · [Claim: Ralph-Grenze bei Bestandscode](../claims/ralph-grenze-bestandscode.md)
- [Quelle: OpenAI Harness Engineering](../sources/openai-harness.md) · [Survey: Agentic Software Issue Resolution](../sources/arxiv-issue-resolution.md) · [Claude Code](../sources/claude-code.md) · [GitHub Spec Kit](../sources/spec-kit.md)
- [04 Repository als Gedächtnis](04_repo-als-gedaechtnis.md) · [05 Kleine Batches](05_kleine-batches.md) · [06 Architektur-Invarianten](06_architektur-invarianten.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [13 Wirkung statt Output](13_wirkung-statt-output.md)
