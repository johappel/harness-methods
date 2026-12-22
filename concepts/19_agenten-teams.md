---
type: concept
id: agenten-teams
titel: "19 Agenten-Teams und Übergaben – Festlegen, wer steuert und was mitwandert"
cluster: arbeitsweise
reife: aufkommend
beleglage: begrenzt
status: aktuell
aktualisiert: 2026-12-22
quellen: [claude-code-agent-teams, openai-agents-handoffs, mast-fehlertaxonomie, mseval-coordination-mode]
---
# 19 Agenten-Teams und Übergaben – Festlegen, wer steuert und was mitwandert

> **Kurz gesagt:** Wenn mehrere Agenten zusammenarbeiten, ist die Koordinationsform
> eine eigene Entwurfsentscheidung: Wer steuert, und welcher Kontext wandert mit?

## Worum es geht

Beim Orchestrator-Worker-Aufbau ([15 Agenten-Schwärme](15_agenten-schwaerme.md))
berichten Subagenten an einen Lead. In Agent Teams können sich Teammates dagegen
Aufgaben aus einer gemeinsamen Liste nehmen und einander schreiben
([Quelle](../sources/claude-code-agent-teams.md#kernaussagen)). Bei einem Handoff
übernimmt ein anderer Agent, im OpenAI Agents SDK standardmäßig mit der bisherigen
Historie ([Claim: Handoff](../claims/handoff-verlauf.md)).

## So setzt man es um

1. **Die einfachste Form wählen.** Ein Team nur, wenn Teammates Befunde teilen und
   einander widersprechen sollen; für fokussierte Arbeit mit Rückmeldung reichen
   Subagenten ([Quelle](../sources/claude-code-agent-teams.md#kernaussagen)).
2. **Steuerung benennen.** Festlegen, wer Aufgaben vergibt, wer abschließt und wer
   abbricht.
3. **Den übergebenen Kontext festlegen.** Entscheiden, was mitwandert und was
   gefiltert wird.
4. **Koordination prüfen wie Code.** Die Form an eigenen Aufgaben vergleichen;
   Fehler auch im Zusammenspiel suchen, nicht nur beim Modell
   ([Claim: Systemdesign](../claims/mast-systemdesign.md)).

## Wo es endet

Die Belege sind zwei Anbieterdokumentationen und zwei Preprints. Sie zeigen nicht,
dass Teams oder Handoffs bessere Ergebnisse liefern. Agent Teams sind laut Anbieter
experimentell ([Claim: Status](../claims/claude-code-teams-experimentell.md)) und
verbrauchen deutlich mehr Tokens ([Claim: Aufwand](../claims/claude-code-teams-aufwand.md)).
Dass die Topologie Ergebnisse stark verschieben kann, stammt aus einem kleinen
Benchmark ([Claim: Streuung](../claims/mseval-topologie-streuung.md)). Die Schritte
2 bis 4 sind redaktionelle Empfehlungen.

## Belege und Verbindungen

- [Claim: Handoff](../claims/handoff-verlauf.md) · [Claim: Status](../claims/claude-code-teams-experimentell.md) · [Claim: Aufwand](../claims/claude-code-teams-aufwand.md)
- [Claim: Fehlermodi](../claims/mast-fehlermodi.md) · [Claim: Systemdesign](../claims/mast-systemdesign.md) · [Claim: Streuung](../claims/mseval-topologie-streuung.md)
- [Quelle: Claude Code Agent Teams](../sources/claude-code-agent-teams.md) · [Quelle: OpenAI Handoffs](../sources/openai-agents-handoffs.md)
- [Quelle: MAST](../sources/mast-fehlertaxonomie.md) · [Quelle: MSEval](../sources/mseval-coordination-mode.md)
- Verwandte Konzepte: [15 Agenten-Schwärme](15_agenten-schwaerme.md) · [14 Graph-Orchestrierung](14_graph-orchestrierung.md) · [03 Kontext-Kuratierung](03_kontext-kuratierung.md)
