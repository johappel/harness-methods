---
type: pflege-auftrag
id: 2026-12-20-agenten-schwaerme-mehr-agenten-nur-fuer-unabhaen
titel: "Agenten-Schwärme – Mehr Agenten nur für unabhängige Arbeit"
status: eingegangen
erstellt: 2026-12-20
ausloeser: "Frage aus der Session am 2026-12-20: Welche Methoden gibt es zu Agent Swarms? Anschließend bestätigt: dazu eine Konzeptnotiz im Bundle und eine methodische Ausarbeitung."
betroffen: [anthropic-multiagent, orchestrator-worker, schwarm-grenzen, schwarm-kosten, delegationsauftrag, agenten-schwaerme]
---
# Pflegeauftrag: Agenten-Schwärme – Mehr Agenten nur für unabhängige Arbeit

## Auslöser und Beobachtung

Im Bestand gibt es keine Konzeptnotiz zu mehreren arbeitsteiligen Agenten.
Verwandte Stellen sind [03 Kontext-Kuratierung](../../concepts/03_kontext-kuratierung.md)
(getrennte Subagenten als Mittel der Kontextkuratierung) und
[14 Graph-Orchestrierung](../../concepts/14_graph-orchestrierung.md)
(Nebenläufigkeit, Schreibkonflikte, Runtime). Der vorhandene
[Anthropic-Rohauszug](../../sources/raw/anthropic-context.md) nennt
Multi-Agenten-Architekturen nur als eine Technik für lange Aufgaben.
Die Sessionfrage nach Methoden für „Agent Swarms“ hat diesen Bedarf
ausgelöst. Die Erkenntnis stammt aus einer Anbieter-Praxisquelle, nicht aus
einer unabhängigen Studie.

## Gewünschte Wirkung

Eine eigenständige Konzeptnotiz erklärt die Kernentscheidung für oder gegen
mehrere Agenten: Arbeitsteilung lohnt sich vor allem bei unabhängigen,
parallelisierbaren Scheiben mit getrennten Kontexten. Sie macht die
Methoden auffindbar – Orchestrator-Worker, klare Delegationsaufträge,
maßvoller Aufwand, Trennung der Schreibbereiche und unabhängige Prüfung –
und nennt die Grenzen: Koordinationsaufwand, Tokenkosten, gemeinsamer
Zustand und dichte Abhängigkeiten.

Ausdrücklich nicht: keine Tool-Rangliste, keine Empfehlung, immer größere
Zahlen von Agenten einzusetzen, keine behauptete Produktivitätssteigerung
und keine Darstellung der Anbieterergebnisse als unabhängige Evidenz.

## Bekannte betroffene Dateien

- `sources/raw/anthropic-multiagent.md` (neu)
- `sources/anthropic-multiagent.md` (neu)
- `claims/orchestrator-worker.md`, `claims/schwarm-grenzen.md`,
  `claims/schwarm-kosten.md`, `claims/delegationsauftrag.md` (neu)
- `concepts/15_agenten-schwaerme.md` (neu)
- `_meta/beziehungen.md` (neue Zeilen)
- `CONTEXT.md`, `concepts/03_kontext-kuratierung.md`,
  `concepts/14_graph-orchestrierung.md` (Verweise)

## Grenzen

Genutzt wird genau eine neue Quelle: der Anthropic-Engineeringbeitrag
„How we built our multi-agent research system“ (2025-06-13). Es werden
keine bestehenden Aussagen umgedeutet und keine Cluster umgebaut. Die
Freigabe erteilt ein vom analysierenden Lead getrennter Prüf-Agent; erst
danach wird das Delta angewendet. Der Bestand wird nur im Umfang des
freigegebenen Deltas geändert.
