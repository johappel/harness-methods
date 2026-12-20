---
type: source
key: anthropic-context
titel: "Effective context engineering for AI agents"
urheber: "Anthropic"
datum: 2025-09-29
quelle: https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
quelle_typ: anbieterdokumentation
status: geprueft
abgerufen: 2026-12-20
roh: raw/anthropic-context.md
---
# Anthropic – Kontext ist eine endliche Ressource

## Was die Quelle ist

Ein Forschungsbeitrag des Anbieterlabors Anthropic über „context engineering“ für
Agenten. Er erklärt Begriffe, mentale Modelle und Techniken für lange Aufgaben.
Genutzt wird der [Rohauszug](raw/anthropic-context.md).

## Kernaussagen

- Kontext ist endlich und hat abnehmenden Grenznutzen; mit wachsender Tokenzahl
  sinkt die Treffsicherheit beim Erinnern
  ([attention-budget](raw/anthropic-context.md#attention-budget),
  [context-rot](raw/anthropic-context.md#context-rot)).
- Gutes Kontext-Engineering sucht die kleinste Menge hochsignaler Tokens, die
  das gewünschte Ergebnis wahrscheinlich macht
  ([smallest-set](raw/anthropic-context.md#smallest-set)).
- Für lange Aufgaben nennen die Autoren Verdichtung, strukturierte Notizen und
  getrennte Subagenten als unterschiedliche Werkzeuge
  ([long-horizon](raw/anthropic-context.md#long-horizon)).

## Wo sie endet

Die Quelle ist ein Anbieterbeitrag, keine unabhängige systematische Übersicht.
Sie nennt Forschung zu „context rot“, führt sie aber nicht als kontrollierte
Studie aus. „Kleinste Menge“ heißt nicht „möglichst kurz“: Der Beitrag betont,
dass ausreichend Information nötig bleibt. Die Techniken sind heuristisch und
vom Modell, Werkzeugkasten und Task abhängig.

## Verwandte Konzepte

- [03 Kontext-Kuratierung](../concepts/03_kontext-kuratierung.md)
- [04 Repository als Gedächtnis](../concepts/04_repo-als-gedaechtnis.md)
- [08 Ausführbare Prüfungen](../concepts/08_ausfuehrbare-pruefungen.md)
