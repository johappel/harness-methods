---
type: pflege-auftrag
id: 2026-12-21-agenten-teams-und-uebergaben
titel: "Agenten-Teams und Übergaben"
status: eingegangen
erstellt: 2026-12-21
ausloeser: "Frage aus der Session am 2026-12-21: Welche Art der Orchestrierung fehlt im Bestand? Antwort: Teams. Anschließend bestätigt: Anfrage anlegen."
betroffen: [agenten-schwaerme, graph-orchestrierung, orchestrator-worker]
---
# Pflegeauftrag: Agenten-Teams und Übergaben

## Auslöser und Beobachtung

Der Bestand beschreibt zwei Koordinationsformen: Graph-Orchestrierung
([14 Graph-Orchestrierung](../../concepts/14_graph-orchestrierung.md)) und
Orchestrator-Worker mit berichtenden Subagenten
([15 Agenten-Schwärme](../../concepts/15_agenten-schwaerme.md),
[Claim Orchestrator-Worker](../../claims/orchestrator-worker.md)). Nicht
behandelt werden:

1. Agenten-Teams: gleichrangige Agenten mit eigenem Kontext, direkter
   Nachrichtenkommunikation und einer gemeinsamen Aufgabenliste mit
   Selbstübernahme.
2. Handoffs: Übergabe der Kontrolle von einem Agenten an den nächsten
   (z. B. Triage → Spezialist), sequenziell.
3. Rollenteams als Struktur (z. B. Planer, Umsetzer, Prüfer als getrennte
   Agenten).

Die einzige Agentenquelle im Bestand
([Anthropic Multi-Agent](../../sources/anthropic-multiagent.md)) beschreibt
Orchestrator-Worker. Ob Peer-Teams belegt werden können, ist nicht geprüft.

## Gewünschte Wirkung

Ein eigenes Konzept „Agenten-Teams und Übergaben“ grenzt diese Formen gegen
15 ab: Wann gleichrangige Koordination sinnvoll ist, welche Regeln aus 15
(kein gemeinsamer Zustand, ein Schreiber pro Bereich, Übergabe als Artefakt,
unabhängige Prüfung) dort gelten und welche zusätzlich nötig werden
(Eigentum an Aufgaben, Nachrichtenreihenfolge, Abbruch, wer den Lauf
abschließt). Handoffs werden als Sonderfall dieser Übergabelogik behandelt.

Ausdrücklich nicht: keine Empfehlung, mehr Agenten einzusetzen; keine
Tool- oder Produktrangliste; keine Aussage über Produktivität; keine
Peer-Teams als belegte Praxis, solange keine Quelle sie stützt. Fehlt ein
Beleg, bleibt die Aussage als Lücke markiert.

## Bekannte betroffene Dateien

- `concepts/15_agenten-schwaerme.md` (Abgrenzung und Verweis)
- `concepts/14_graph-orchestrierung.md` (Verweis)
- `claims/orchestrator-worker.md` (Abgrenzung)
- neues Konzept `concepts/` (Nummer und Name nach Analyse)
- `_meta/beziehungen.md` (typisierte Beziehungen, redaktionell)
- neue Quelle für Peer-Teams oder Handoffs, nur falls ein Beleg gefunden wird (`sources/`, `sources/raw/`)

## Grenzen

Keine Änderung an den Claims ohne neuen Beleg. Keine Neustrukturierung der
Cluster. Die Freigabe erteilt ein Mensch oder ein vom Analysierenden
getrennter Prüf-Agent; der analysierende Agent gibt nie selbst frei.
