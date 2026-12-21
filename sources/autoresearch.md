---
type: source
key: autoresearch
titel: "karpathy/autoresearch – README und Agenten-Anweisung"
urheber: "Andrej Karpathy (Repository karpathy/autoresearch)"
datum: 2026-03
quelle: https://github.com/karpathy/autoresearch
quelle_typ: anbieterdokumentation
status: geprueft
abgerufen: 2026-12-21
roh: raw/autoresearch.md
---
# karpathy/autoresearch – Quellennotiz

## Was die Quelle ist

Das öffentliche Repository `karpathy/autoresearch` (Lizenz MIT, README-Stand
März 2026, Abruf 2026-12-21). Es enthält ein kleines Trainingsprojekt für eine
einzelne GPU, abgeleitet von nanochat, und eine Anweisung `program.md`, mit der
ein Coding-Agent selbständig Experimente an `train.py` durchführt. Genutzt werden
der [README-Auszug](raw/autoresearch.md) und der Auszug aus
`program.md`, der im Rohauszug ebenfalls liegt
(`raw/autoresearch.md`); die Notiz stützt sich auf beide.

Der Typ ist als `anbieterdokumentation` geführt. Das Schema kennt keinen
Typ „Code-Repository“; die Eigendarstellung des Autors ist die Dokumentation.

## Kernaussagen

- Der Agent ändert nur `train.py`; die Auswertung in `prepare.py` gilt als
  unveränderlicher Maßstab ([cannot-modify](raw/autoresearch.md#cannot-modify)).
- Jede Änderung läuft mit festem Zeitbudget von fünf Minuten und wird über
  `val_bpb` verglichen ([budget](raw/autoresearch.md#budget),
  [how-it-works](raw/autoresearch.md#how-it-works)).
- Bei verbessertem Wert bleibt die Änderung, sonst wird per Git zurückgesetzt
  ([keep-or-discard](raw/autoresearch.md#keep-or-discard)).
- Die Anweisung verbietet das Anhalten nach dem Start
  ([never-stop](raw/autoresearch.md#never-stop)).

## Wo sie endet

Das Repository beschreibt ein Trainingsexperiment für Sprachmodelle auf einer
GPU. Es enthält keine Aussagen zu Wissensbasen, Wikis oder Dokumentation. Es
gibt keine Leistungsbelege: Die Angaben zu Experimenten pro Stunde und Nacht sind
Berechnungen aus dem Zeitbudget, keine Messungen des Ergebnisses. Die Qualität
des Ergebnisses hängt am festen Maßstab; eine Übertragung auf Wissensnotizen, für
die es keinen solchen Maßstab gibt, ist nicht belegt.

## Verwandte Konzepte

- [08 Ausführbare Prüfungen](../concepts/08_ausfuehrbare-pruefungen.md)
- [07 Autonomiestufen](../concepts/07_autonomiestufen.md)
- [11 Menschliche Verantwortung](../concepts/11_menschliche-verantwortung.md)
