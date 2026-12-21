---
type: claim
id: autoresearch-mechanik
titel: "Autoresearch verbessert einen festen, im Agentenlauf unveränderlichen Messwert in einer Schleife: Verbesserung bleibt, Rest wird verworfen"
status: geprueft
geprueft: 2026-12-21
beleglage: begrenzt
quellen: [autoresearch]
---
# Messwert-Schleife mit Verwerfen

## Behauptung

Im Repository `karpathy/autoresearch` ändert der Agent nur `train.py`. Jede
Änderung wird über ein festes Zeitbudget und den Wert `val_bpb` gemessen, der in
`prepare.py` definiert ist und nicht verändert werden darf. Verschlechterungen
werden per Git zurückgesetzt.

## Beleg

> The metric is val_bpb (validation bits per byte) — lower is better, and vocab-size-independent so architectural changes are fairly compared.

— [Rohauszug autoresearch README](../sources/raw/autoresearch.md#how-it-works)

> Modify the evaluation harness. The evaluate_bpb function in prepare.py is the ground truth metric.

— [Rohauszug autoresearch program.md](../sources/raw/autoresearch.md#cannot-modify)

> If val_bpb is equal or worse, you git reset back to where you started

— [Rohauszug autoresearch program.md](../sources/raw/autoresearch.md#keep-or-discard)

## Prüfung

Am 2026-12-21 gegen beide Rohauszüge geprüft. Die Zitate belegen die Mechanik
wörtlich. Nicht belegt ist, dass die Schleife ein besseres Ergebnis liefert: Das
Repository enthält keine Auswertung über Läufe hinweg.

## Sichere Formulierung

Das Repository beschreibt eine Schleife aus Änderung, festem Zeitbudget, Messung
an `val_bpb` und Zurücksetzen bei Verschlechterung. Ob sie zu besseren Modellen
führt, zeigt das Repository nicht.

## Grenzen

Eine Quelle, Projektdokumentation des Autors, ohne unabhängige Auswertung. Die
Mechanik gilt für Sprachmodelltraining mit einem Messwert, der sich ohne Urteil
eines Menschen berechnen lässt. Auf Wissensbestände ohne solchen Messwert ist sie
nicht übertragbar, ohne dass das gezeigt wäre.
