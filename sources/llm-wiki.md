---
type: source
key: llm-wiki
titel: "LLM Wiki – A pattern for building personal knowledge bases using LLMs"
urheber: "Andrej Karpathy"
datum: 2026-04
quelle: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
quelle_typ: erfahrungsbericht
status: geprueft
abgerufen: 2026-12-21
roh: raw/llm-wiki.md
---
# LLM Wiki – Quellennotiz

## Was die Quelle ist

Ein GitHub-Gist (Datei `llm-wiki.md`, angelegt im April 2026) des Autors, der
sich selbst als „idea file“ bezeichnet. Er ist zum Kopieren in einen LLM-Agenten
gedacht und beschreibt ein Muster, keine Implementierung. Genutzt wird der
[Rohauszug](raw/llm-wiki.md) mit den Abschnitten Kernidee, Architektur,
Operationen, Index und Log sowie dem Hinweis auf den abstrakten Charakter.

## Kernaussagen

- Ein LLM baut aus unveränderlichen Rohquellen ein persistentes, verlinktes
  Markdown-Wiki auf und hält es aktuell, statt bei jeder Frage neu zu synthetisieren
  ([kernidee](raw/llm-wiki.md#kernidee)).
- Drei Schichten: Rohquellen, vom LLM gepflegtes Wiki und ein Schema, das
  Konventionen und Abläufe festhält ([architektur](raw/llm-wiki.md#architektur)).
- Drei wiederkehrende Operationen: Ingest, Query und Lint; gute Antworten können
  als neue Seiten zurückfließen ([operationen](raw/llm-wiki.md#operationen)).
- `index.md` katalogisiert inhaltlich, `log.md` protokolliert chronologisch
  ([index-und-log](raw/llm-wiki.md#index-und-log)).

## Wo sie endet

Der Text ist nach eigener Aussage bewusst abstrakt und beschreibt keine
implementierte Lösung ([grenzen](raw/llm-wiki.md#grenzen)). Er enthält keine
kontrollierte Evaluation. Aussagen über geringen Wartungsaufwand und über die
Eignung des Index-Ansatzes bei moderatem Umfang sind Erfahrungsbehauptungen des
Autors. Lint ist eine Modellprüfung ohne ausführbares Signal.

## Verwandte Konzepte

- [17 LLM-Wiki](../concepts/17_llm-wiki.md)
- [03 Kontext-Kuratierung](../concepts/03_kontext-kuratierung.md)
- [04 Repository als Gedächtnis](../concepts/04_repo-als-gedaechtnis.md)
- [08 Ausführbare Prüfungen](../concepts/08_ausfuehrbare-pruefungen.md)
- [11 Menschliche Verantwortung](../concepts/11_menschliche-verantwortung.md)
- [16 Interpretable Context Methodology (ICM)](../concepts/16_interpretable-context-methodology.md)
