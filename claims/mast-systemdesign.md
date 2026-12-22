---
type: claim
id: mast-systemdesign
titel: "Die MAST-Autoren führen viele Fehler auf Systemdesign und Agentenkoordination zurück, nicht allein auf das Modell"
status: geprueft
geprueft: 2026-12-21
beleglage: begrenzt
quellen: [mast-fehlertaxonomie]
---
# MAST: Fehler liegen oft im Systemdesign

## Behauptung

Die Autoren des MAST-Preprints sehen viele Fehler in Multi-Agenten-Systemen in
Organisation und Koordination der Agenten, nicht nur in den Grenzen einzelner
LLM-Agenten. Sie räumen zugleich ein, dass einige Fehler auf grundlegende
LLM-Grenzen zurückgehen.

## Beleg

> MAS failure is not merely a function of challenges in the underlying model; a well-designed MAS can result in performance gain when using the same underlying model.

— [Rohauszug MAST](../sources/raw/mast-fehlertaxonomie.md#systemdesign)

> We acknowledge that some MAS failures can stem from fundamental limitations of current LLMs

— [Rohauszug MAST](../sources/raw/mast-fehlertaxonomie.md#llm-grenzen)

## Prüfung

Am 2026-12-21 gegen den Volltext geprüft: beide Sätze wörtlich vorhanden
(Abschnitt 4 und Einleitung). Abschnitt 5.3 enthält die Vermutung, dass
Basismodell-Verbesserungen allein nicht ausreichen; sie ist dort als Vermutung
formuliert.

## Sichere Formulierung

Die MAST-Autoren (2025) argumentieren, dass viele Fehler in Multi-Agenten-Systemen
aus Systemdesign und Agentenkoordination entstehen und nicht allein aus den
Modellen; sie halten Modellgrenzen für einen Teil der Fehler.

## Grenzen

Eine Argumentation und Taxonomie aus einem Preprint, keine experimentelle Trennung
von Design- und Modellfehlern. Die Aussage ist eine Interpretation der Autoren, kein
Messergebnis. Die Frameworks der Untersuchung stammen aus 2025.
