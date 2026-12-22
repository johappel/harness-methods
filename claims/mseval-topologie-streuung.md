---
type: claim
id: mseval-topologie-streuung
titel: "Laut MSEval verschiebt die Wahl der Koordinationstopologie bei gleichen Aufgaben und Modellen die Scores um über 30 Punkte"
status: geprueft
geprueft: 2026-12-21
beleglage: begrenzt
quellen: [mseval-coordination-mode]
---
# MSEval: Topologie verschiebt Scores

## Behauptung

Bei identischen Aufgaben und Modellen verschiebt die Wahl der Koordinationstopologie
die Bewertung eines Multi-Agenten-Coding-Ergebnisses um über 30 Punkte und verdoppelt
die Laufzeit.

## Beleg

> For identical tasks and models, varying the topology shifts scores by over 30 points and doubles wall-clock time.

— [Rohauszug MSEval](../sources/raw/mseval-coordination-mode.md#streuung)

## Prüfung

Am 2026-12-21 gegen den Volltext des arXiv-Preprints 2607.27877 geprüft: Der Satz
steht wörtlich im Abstract. Die Aussage stammt aus einem Preprint mit zehn Projekten
und Uni-Capstone-Aufgaben. Die Laufzahl ist im Text widersprüchlich (100 im Abstract,
300 im Ergebnisteil), das berührt diese Aussage nicht direkt, aber die Stichprobe.

## Sichere Formulierung

Laut einem arXiv-Preprint (MSEval, 2026) verschob die Wahl der Koordinationstopologie
bei zehn Uni-Capstone-Projekten die Bewertung um über 30 Punkte; die Laufzeit
verdoppelte sich.

## Grenzen

Preprint ohne Peer-Review-Nachweis. Zehn Projekte, überwiegend Web-Anwendungen,
kein vollständiger Software-Lebenszyklus. Die Aussage belegt Streuung, nicht, welche
Topologie überlegen ist. Keine Übertragbarkeit auf Teams im Alltag.
