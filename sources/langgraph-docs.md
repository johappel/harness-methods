---
type: source
key: langgraph-docs
titel: "LangGraph overview"
urheber: "LangChain"
datum: "o. D. (Abruf 2026-12-20)"
quelle: https://docs.langchain.com/oss/python/langgraph/overview
quelle_typ: anbieterdokumentation
status: geprueft
abgerufen: 2026-12-20
roh: raw/langgraph-docs.md
---
# LangGraph – Orchestrierungs-Runtime für zustandsbehaftete Agenten

## Was die Quelle ist

Die offizielle Übersichtsseite der LangGraph-Dokumentation von LangChain, abgerufen
am 20. Dezember 2026. Sie beschreibt LangGraph als Low-Level-Framework und
Runtime für lang laufende, zustandsbehaftete Agenten. Genutzt wird der
[Rohauszug](raw/langgraph-docs.md).

## Kernaussagen

- Workflows werden als Graphen aus gemeinsamem Zustand, Knoten und Kanten
  modelliert; deterministische und LLM-getriebene Schritte können sich abwechseln
  ([definition](raw/langgraph-docs.md#definition)).
- Der Fokus liegt auf Ausführungsfähigkeiten wie dauerhafter Ausführung,
  Streaming und Human-in-the-Loop; Prompts und Agentenarchitektur werden nicht
  vorgeschrieben ([scope](raw/langgraph-docs.md#scope)).
- Explizite Kontrolle über Zustand und Kontrollfluss ist das Auswahlkriterium;
  Persistenz und Unterbrechungen sind eingebaute Primitiven
  ([when](raw/langgraph-docs.md#when),
  [capabilities](raw/langgraph-docs.md#capabilities)).

## Wo sie endet

Anbieterdokumentation eines Framework-Herstellers, keine unabhängige
Wirkungs- oder Komplexitätsstudie. Sie beschreibt, wofür LangGraph gedacht ist,
nicht wie viel Aufwand ein konkretes Team damit spart. Die Seite ist nicht
datiert. Die Aussage, dass LangGraph eine andere Schicht als eine Methode wie
ICM besetzt, ist unsere Einordnung und kein Zitat der Dokumentation.

## Verwandte Konzepte

- [14 Graph-Orchestrierung](../concepts/14_graph-orchestrierung.md)
- [07 Autonomiestufen](../concepts/07_autonomiestufen.md)
- [08 Ausführbare Prüfungen](../concepts/08_ausfuehrbare-pruefungen.md)
- [09 Deterministische Leitplanken](../concepts/09_deterministische-leitplanken.md)
- [10 Sicherheit als Pflichtprüfung](../concepts/10_sicherheit-als-pflichtpruefung.md)
