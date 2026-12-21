---
type: concept
id: llm-wiki
titel: "17 LLM-Wiki – Wissensbasis, die das LLM dauerhaft pflegt"
cluster: arbeitsweise
reife: aufkommend
beleglage: begrenzt
status: aktuell
aktualisiert: 2026-12-21
quellen: [llm-wiki]
---
# 17 LLM-Wiki – Wissensbasis, die das LLM dauerhaft pflegt

> **Kurz gesagt:** Ein LLM baut aus unveränderlichen Rohquellen eine verlinkte
> Markdown-Wissensbasis auf und pflegt sie laufend, statt bei jeder Frage aus den
> Rohdokumenten neu zu suchen und zu synthetisieren.

## Worum es geht

Beim klassischen Abruf (RAG) sucht das LLM bei jeder Frage passende Ausschnitte
und setzt sie neu zusammen; nichts sammelt sich an. Beim LLM-Wiki verdichtet das
LLM jede neue Quelle in drei Schichten: unveränderliche Rohquellen, ein vom LLM
geschriebenes Wiki aus Zusammenfassungen, Entitäts- und Themenseiten sowie ein
Schema mit Konventionen. Index und Log dienen der Navigation und der
Nachvollziehbarkeit. Der Mensch wählt Quellen und Fragen aus; das LLM schreibt
und pflegt das Wiki. Die Idee stammt aus einem Idea File des Autors und ist
ausdrücklich ein Muster, keine fertige Software.

## So setzt man es um

1. Quellen in eine unveränderliche Rohsammlung legen; das LLM liest sie, schreibt sie nicht.
2. Bei jeder neuen Quelle Zusammenfassung schreiben, betroffene Seiten
   aktualisieren, Index und Log fortschreiben lassen.
3. Fragen gegen das Wiki beantworten lassen, mit Belegen; gute Antworten als
   Seiten zurück ins Wiki legen.
4. Regelmäßig ein Lint-Lauf auf Widersprüche, veraltete Aussagen, verwaiste
   Seiten und Lücken ansetzen. Dessen Ergebnisse vor der Übernahme von einem
   Menschen prüfen lassen.

## Wo es endet

- **Eine Primärquelle:** ein selbstveröffentlichtes Idea File ohne Implementierung
  und ohne kontrollierte Evaluation ([Claim: Grenzen der Primärquelle](../claims/llm-wiki-grenzen.md)).
- **Lint ist eine Modellprüfung.** Das LLM prüft das eigene Wiki; ein
  ausführbares Gate ist das nicht. Wo Genauigkeit zählt, braucht es unabhängige
  Prüfungen nach [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md).
- **Schreibzuständigkeit ist keine Freigabe.** Dass das LLM das Wiki schreibt,
  ersetzt keine menschliche Prüfung und Verantwortung
  ([11 Menschliche Verantwortung](11_menschliche-verantwortung.md)).
- **Kein Ersatz für ICM.** Das Wiki bildet eine Wissensschicht. Es trägt keine
  Stufenverträge; dafür bleibt [16 Interpretable Context Methodology](16_interpretable-context-methodology.md) zuständig.
- **Wartungsaufwand und Skalierung** sind Erfahrungsbehauptungen des Autors
  ([Claim: Betrieb](../claims/llm-wiki-betrieb.md)).

## Belege und Verbindungen

- [Beleg: Kernidee](../claims/llm-wiki-kernidee.md) · [Beleg: Schichten](../claims/llm-wiki-schichten.md) · [Beleg: Betrieb](../claims/llm-wiki-betrieb.md) · [Beleg: Grenzen](../claims/llm-wiki-grenzen.md)
- [Quelle: LLM Wiki – Idea File](../sources/llm-wiki.md)
- Verwandte Konzepte: [03 Kontext-Kuratierung](03_kontext-kuratierung.md) · [04 Repository als Gedächtnis](04_repo-als-gedaechtnis.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [11 Menschliche Verantwortung](11_menschliche-verantwortung.md) · [16 Interpretable Context Methodology (ICM)](16_interpretable-context-methodology.md)
