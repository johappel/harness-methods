---
type: source
key: spec-kit
titel: "GitHub Spec Kit – Documentation"
urheber: "GitHub"
datum: 2026-11-04
quelle: https://github.com/github/spec-kit/blob/main/docs/index.md
quelle_typ: anbieterdokumentation
status: geprueft
abgerufen: 2026-12-20
roh: raw/spec-kit.md
---
# GitHub Spec Kit – Dokumentation

## Was die Quelle ist

Produktdokumentation des Open-Source-Werkzeugs Spec Kit. Sie beschreibt einen
strukturierten Prozess für Coding-Agenten: spezifizieren, planen, Aufgaben
ableiten, implementieren, gegen die Spezifikation konvergieren. Dazu kommen
eigene Einstiege für Fehlerbehebung und Ideenbewertung. Genutzt wird der
[Rohauszug](raw/spec-kit.md).

## Kernaussagen

- Der Zweck ist, Absicht und Evidenz vor der Implementierung zu halten
  ([purpose](raw/spec-kit.md#purpose)).
- Der Kerndurchlauf heißt Specify → Plan → Tasks → Implement → Converge; jedes
  Artefakt speist das nächste
  ([core-flow](raw/spec-kit.md#core-flow), [phases](raw/spec-kit.md#phases)).
- Fehlerbehebung und Ideenbewertung sind eigenständige Einstiege, keine
  Pflichtphasen für jedes Vorhaben
  ([entry-points](raw/spec-kit.md#entry-points)).

## Wo sie endet

Die Dokumentation beschreibt ein Werkzeug und seinen beabsichtigten Ablauf; sie
ist keine unabhängige Wirkungsstudie. Der Umfang der Seite (viele Integrationen,
Erweiterungen, wechselnde Befehle) zeigt, dass sich Oberfläche und Prozess schnell
ändern. Ob und unter welchen Bedingungen Spec-Driven Development Produktivität
oder Qualität verbessert, ist damit nicht belegt.

## Verwandte Konzepte

- [02 Spec-first](../concepts/02_spec-first.md)
- [04 Repository als Gedächtnis](../concepts/04_repo-als-gedaechtnis.md)
- [08 Ausführbare Prüfungen](../concepts/08_ausfuehrbare-pruefungen.md)
- [12 Pflege durch Reparatur](../concepts/12_pflege-durch-reparatur.md)
