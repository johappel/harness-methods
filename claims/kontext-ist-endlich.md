---
type: claim
id: kontext-ist-endlich
titel: "Anthropic behandelt Kontext als endliche Aufmerksamkeitsressource und empfiehlt die kleinste hochsignale Tokenmenge"
status: geprueft
geprueft: 2026-12-20
beleglage: mittel
quellen: [anthropic-context]
---
# Kontext ist eine endliche Ressource

## Behauptung

Anthropics Beitrag beschreibt den Kontext eines Sprachmodells als endliche
Aufmerksamkeitsressource: Mit mehr Tokens sinkt die Treffsicherheit beim
Erinnern. Sein Leitprinzip ist deshalb die kleinste Menge hochsignaler Tokens,
die das gewünschte Ergebnis wahrscheinlich macht.

## Beleg

> Context, therefore, must be treated as a finite resource with diminishing marginal returns.

— [Rohauszug Anthropic](../sources/raw/anthropic-context.md#attention-budget)

> As the number of tokens in the context window increases, the model’s ability to accurately recall information from that context decreases.

— [Rohauszug Anthropic](../sources/raw/anthropic-context.md#context-rot)

> Given that LLMs are constrained by a finite attention budget, good context engineering means finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome.

— [Rohauszug Anthropic](../sources/raw/anthropic-context.md#smallest-set)

## Prüfung

Am 2026-12-20 gegen den Rohauszug geprüft. Die Formulierungen stammen aus einem
Anbieterbeitrag, der sich auf interne Beobachtungen und veröffentlichte
Forschung zu „context rot“ stützt. Der Claim gibt die Quelle wieder, ohne deren
Mechanismus als allgemeingültiges Gesetz zu setzen.

## Sichere Formulierung

„Anthropic beschreibt Kontext als endliche Aufmerksamkeitsressource: Mit
wachsendem Kontext kann die Treffsicherheit abnehmen. Die Empfehlung lautet,
die kleinste Menge hochsignaler Tokens zu wählen, die die Aufgabe noch
vollständig trägt.“

## Grenzen

Anbieterdarstellung, keine unabhängige systematische Übersicht. „Kleinste Menge“
ist nicht mit „möglichst kurzer Prompt“ gleichzusetzen; die Quelle fordert
ausreichend Information. Ergebnisse hängen von Modell, Aufgabe und Werkzeugen ab.
