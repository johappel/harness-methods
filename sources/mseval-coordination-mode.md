---
type: source
key: mseval-coordination-mode
titel: "An Empirical Study of Coordination Mode as the First-Class Citizen in From-Scratch Multi-Agent Coding"
urheber: "Yanyu Ren, Yunfeng Bai, Xizheng Wang, Li Chen, Dan Li (Tsinghua University; Zhongguancun Laboratory)"
datum: 2026-07
quelle: https://arxiv.org/abs/2607.27877
quelle_typ: preprint
status: geprueft
abgerufen: 2026-12-21
roh: raw/mseval-coordination-mode.md
---
# MSEval – Koordinationsmodus als Variable – Quellennotiz

## Was die Quelle ist

Ein arXiv-Preprint (v1, 30.07.2026) mit dem Benchmark MSEval. Untersucht wird,
wie die Koordinationstopologie die Funktionsvollständigkeit, Laufzeit und
Tokenkosten von Multi-Agenten-„Vibe Coding“ beeinflusst. Grundlage sind zehn
Uni-Capstone-Projekte, zehn Koordinationsmodi und eine Bewertung per Grader.
Genutzt wird der [Rohauszug](raw/mseval-coordination-mode.md).

## Kernaussagen

- Laut Abstract verschiebt die Wahl der Topologie bei gleichen Aufgaben und
  Modellen die Scores um über 30 Punkte und verdoppelt die Laufzeit
  ([streuung](raw/mseval-coordination-mode.md#streuung)).
- Der Abstract nennt strukturierte Pipelines als am schnellsten und mit der
  höchsten Qualität ([aufsicht](raw/mseval-coordination-mode.md#aufsicht)). Die
  Aussage zur starken Aufsicht ist im Text nicht eindeutig aufgelöst; siehe
  unten.
- Ein Mode ist nach den Autoren eine Instanz derselben Vorlage mit vier
  Objekten ([topologie](raw/mseval-coordination-mode.md#topologie)).

## Wo sie endet

- Die Laufzahl ist widersprüchlich: Der Abstract nennt 100 Läufe, der
  Ergebnisteil 300 Läufe im vollen Raster
  ([laufzahl](raw/mseval-coordination-mode.md#laufzahl)).
- Die Aufsichtsaussage im Abstract passt nicht zur Anhang-Tabelle, in der die
  Aufsichtsvariante über dem Gesamtmittel liegt. Eine Aussage zur Aufsicht wird
  deshalb nicht aus dieser Quelle übernommen.
- Der Umfang ist begrenzt: zehn Projekte, überwiegend Web-Anwendungen, kein
  vollständiger Software-Lebenszyklus
  ([grenzen](raw/mseval-coordination-mode.md#grenzen)).
- Preprint ohne Peer-Review-Nachweis; die Aussagen zur Codegenerierung sind
  nicht auf Teams im Alltag übertragbar.

## Verwandte Konzepte

- [15 Agenten-Schwärme](../concepts/15_agenten-schwaerme.md)
- [14 Graph-Orchestrierung](../concepts/14_graph-orchestrierung.md)
