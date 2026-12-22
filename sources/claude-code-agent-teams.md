---
type: source
key: claude-code-agent-teams
titel: "Orchestrate teams of Claude Code sessions"
urheber: "Anthropic (Claude Code-Dokumentation)"
datum: unbekannt
quelle: https://code.claude.com/docs/en/agent-teams
quelle_typ: anbieterdokumentation
status: geprueft
abgerufen: 2026-12-21
roh: raw/claude-code-agent-teams.md
---
# Claude Code – Agent Teams – Quellennotiz

## Was die Quelle ist

Die offizielle Dokumentation der Funktion Agent Teams in Claude Code. Die Seite
nennt kein Veröffentlichungsdatum; die höchste genannte Versionsangabe auf
Funktionsebene ist v2.1.317. Genutzt wird der [Rohauszug](raw/claude-code-agent-teams.md).

## Kernaussagen

- Agent Teams koordinieren mehrere Claude-Code-Sitzungen; eine Sitzung ist der
  Lead, die übrigen sind Teammates mit eigenem Kontext
  ([definition](raw/claude-code-agent-teams.md#definition)).
- Teammates können sich Aufgaben aus einer gemeinsamen Liste selbst zuweisen
  ([selbstuebernahme](raw/claude-code-agent-teams.md#selbstuebernahme)) und
  einander direkt schreiben ([nachrichten](raw/claude-code-agent-teams.md#nachrichten)).
- Die Seite stellt Subagenten und Teams gegenüber: Subagenten für fokussierte
  Arbeit mit Rückmeldung, Teams für Teammates, die Ergebnisse teilen und einander
  widersprechen sollen ([vergleich](raw/claude-code-agent-teams.md#vergleich)).

## Wo sie endet

- Die Funktion ist laut Seite experimentell und standardmäßig deaktiviert
  ([experimentell](raw/claude-code-agent-teams.md#experimentell)).
- Bekannte Grenzen sind der feste Lead ([lead](raw/claude-code-agent-teams.md#lead)),
  der höhere Koordinationsaufwand und Tokenverbrauch
  ([aufwand](raw/claude-code-agent-teams.md#aufwand)), und weitere Einschränkungen
  wie das Stoppen von Teammates beim Fortsetzen einer Sitzung.
- Die Seite beschreibt, wie die Funktion arbeitet. Sie ist kein Beleg dafür,
  dass Teams bessere Ergebnisse liefern. Anbieterdokumentation.

## Verwandte Konzepte

- [15 Agenten-Schwärme](../concepts/15_agenten-schwaerme.md)
- [14 Graph-Orchestrierung](../concepts/14_graph-orchestrierung.md)
