---
type: source
key: anthropic-multiagent
titel: "How we built our multi-agent research system"
urheber: "Anthropic"
datum: 2025-06-13
quelle: https://www.anthropic.com/research/multi-agent-research-system
quelle_typ: anbieterdokumentation
status: geprueft
abgerufen: 2026-12-20
roh: raw/anthropic-multiagent.md
---
# Anthropic – Wie ein Multi-Agenten-Recherchesystem gebaut wird

## Was die Quelle ist

Ein Engineering-Beitrag von Anthropic vom 13. Juni 2025 über Architektur, Prompts,
Evaluation und Betrieb des Claude-Research-Multi-Agenten-Systems. Genutzt wird
der [Rohauszug](raw/anthropic-multiagent.md). Die Aussagen sind ein
Praxisbericht des Anbieters über das eigene Produkt.

## Kernaussagen

- Anthropic beschreibt sein Research-System als Orchestrator-Worker-Aufbau:
  Ein Lead-Agent koordiniert und delegiert an spezialisierte Subagenten, die
  parallel arbeiten
  ([orchestrator-worker](raw/anthropic-multiagent.md#orchestrator-worker)).
- Subagenten mit eigenen Kontextfenstern sollen verschiedene Aspekte parallel
  untersuchen. Gemeinsamer Kontext und viele Abhängigkeiten gelten als schlecht
  geeignet; die meisten Coding-Aufgaben hätten laut Beitrag weniger wirklich
  parallelisierbare Teile als Recherche
  ([grenzen](raw/anthropic-multiagent.md#grenzen),
  [eignung](raw/anthropic-multiagent.md#eignung)).
- Der Beitrag nennt rascher wachsende Koordinationskomplexität, einen höheren
  Tokenverbrauch (rund 4× für Agenten, 15× für Multi-Agenten-Systeme gegenüber
  Chats) und Aufwandsregeln nach Aufgabenkomplexität
  ([koordination](raw/anthropic-multiagent.md#koordination),
  [kosten](raw/anthropic-multiagent.md#kosten),
  [aufwand](raw/anthropic-multiagent.md#aufwand)).
- Jeder Subagent braucht ein klares Ziel, Ausgabeformat, Hinweise zu Werkzeugen
  und Quellen sowie Aufgabengrenzen. Für bestimmte Ergebnisse empfiehlt der
  Beitrag persistente Artefakte mit leichten Verweisen an den Lead. Die
  damalige synchrone Ausführung wird als Flaschenhals beschrieben
  ([delegationsauftrag](raw/anthropic-multiagent.md#delegationsauftrag),
  [artefakte](raw/anthropic-multiagent.md#artefakte),
  [synchronitaet](raw/anthropic-multiagent.md#synchronitaet)).
- In einer internen Evaluation übertraf eine Multi-Agenten-Konfiguration ein
  Einzelagenten-System um 90,2 %; der Beitrag nennt besonders breite Fragen mit
  mehreren unabhängigen Richtungen als Stärke
  ([interne-evaluation](raw/anthropic-multiagent.md#interne-evaluation)).

## Wo sie endet

Anbieter-Praxisbericht über ein Rechercheprodukt, keine unabhängige Studie und
keine systematische Messung der Übertragbarkeit auf Softwareentwicklung. Die
genannten Zahlen (90,2 % in einer internen Evaluation, Tokenfaktoren,
Subagentenzahlen) sind Angaben des Anbieters; Methodik, Stichprobe und
Vergleichsbedingungen sind nicht unabhängig nachprüfbar. Der Beitrag beschreibt
Anthropics eigenes System und dessen damalige Grenzen (u. a. synchrone
Ausführung); er ist keine allgemeine Empfehlung für „Agent Swarms“ in jedem
Kontext. Ein Teil der Aussagen ist ausdrücklich zeitgebunden („today“, „yet“).

## Verwandte Konzepte

- [15 Agenten-Schwärme](../concepts/15_agenten-schwaerme.md)
- [14 Graph-Orchestrierung](../concepts/14_graph-orchestrierung.md)
- [03 Kontext-Kuratierung](../concepts/03_kontext-kuratierung.md)
- [08 Ausführbare Prüfungen](../concepts/08_ausfuehrbare-pruefungen.md)
