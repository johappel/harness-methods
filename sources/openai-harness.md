---
type: source
key: openai-harness
titel: "Harness engineering: leveraging Codex in an agent-first world"
urheber: "Ryan Lopopolo, OpenAI"
datum: 2026-02-11
quelle: https://openai.com/index/harness-engineering/
quelle_typ: erfahrungsbericht
status: geprueft
abgerufen: 2026-12-20
roh: raw/openai-harness.md
---
# OpenAI – Harness Engineering

## Was die Quelle ist

Erfahrungsbericht eines OpenAI-Teams über ein internes Beta-Produkt, dessen Code
vollständig von Codex-Agenten geschrieben wurde. Die Autoren beschreiben
Repo-Aufbau, Kontextführung, Architekturregeln, Review- und Aufräumprozesse.
Genutzt wird der [Rohauszug](raw/openai-harness.md).

## Kernaussagen

- Der Teamansatz: Menschen steuern, Agenten führen aus
  ([humans-steer](raw/openai-harness.md#humans-steer)). Der Bericht nennt
  rund eine Million Codezeilen, etwa 1.500 Pull Requests und ein Team von drei
  Ingenieuren ([case-numbers](raw/openai-harness.md#case-numbers)).
- Eine kurze `AGENTS.md` dient als Karte; das Repository ist der Ort für
  versioniertes Wissen, Pläne und Entscheidungen
  ([map-not-manual](raw/openai-harness.md#map-not-manual),
  [repo-memory](raw/openai-harness.md#repo-memory)).
- Architektur wird über maschinell geprüfte Invarianten, enge Grenzen und
  wiederkehrende Aufräumläufe stabilisiert
  ([invariants](raw/openai-harness.md#invariants),
  [golden-principles](raw/openai-harness.md#golden-principles)).

## Wo sie endet

Ein selbst berichteter Einzelfall eines Anbieters, nicht unabhängig auditiert und
nicht als kontrollierte Studie angelegt. Das Team betont selbst, dass das Ergebnis
von Repository-Struktur und Werkzeugen abhängt und nicht ohne vergleichbare
Investition verallgemeinert werden sollte ([limits](raw/openai-harness.md#limits)).
Langfristige Architekturkohärenz über Jahre ist offen. „0 Zeilen handgeschrieben“
ist eine Zuschreibung des Teams und kein Qualitätsmaß.

## Verwandte Konzepte

- [03 Kontext-Kuratierung](../concepts/03_kontext-kuratierung.md)
- [04 Repository als Gedächtnis](../concepts/04_repo-als-gedaechtnis.md)
- [06 Architektur-Invarianten](../concepts/06_architektur-invarianten.md)
- [07 Autonomiestufen](../concepts/07_autonomiestufen.md)
- [11 Menschliche Verantwortung](../concepts/11_menschliche-verantwortung.md)
- [12 Pflege durch Reparatur](../concepts/12_pflege-durch-reparatur.md)
