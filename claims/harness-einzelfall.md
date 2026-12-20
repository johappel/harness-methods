---
type: claim
id: harness-einzelfall
titel: "OpenAI berichtet über einen vollständig agenten-generierten Codebestand – als Einzelfall mit ausdrücklich begrenzter Übertragbarkeit"
status: geprueft
geprueft: 2026-12-20
beleglage: begrenzt
quellen: [openai-harness]
---
# Ein beeindruckender Einzelfall – kein Übertragungsversprechen

## Behauptung

OpenAI beschreibt ein internes Beta-Produkt, dessen Code nach eigenen Angaben
vollständig von Codex geschrieben wurde. Das Team betont selbst, dass das
Ergebnis stark von Repository-Struktur und Werkzeugen abhängt und nicht ohne
ähnliche Investitionen verallgemeinert werden darf.

## Beleg

> We estimate that we built this in about 1/10th the time it would have taken to write the code by hand.

— [Rohauszug OpenAI Harness Engineering](../sources/raw/openai-harness.md#case-numbers)

> Five months later, the repository contains on the order of a million lines of code across application logic, infrastructure, tooling, documentation, and internal developer utilities. Over that period, roughly 1,500 pull requests have been opened and merged with a small team of just three engineers driving Codex. This translates to an average throughput of 3.5 PRs per engineer per day, and surprisingly the throughput has increased as the team has grown to now seven engineers.

— [Rohauszug OpenAI Harness Engineering](../sources/raw/openai-harness.md#case-numbers)

> This behavior depends heavily on the specific structure and tooling of this repository and should not be assumed to generalize without similar investment—at least, not yet.

— [Rohauszug OpenAI Harness Engineering](../sources/raw/openai-harness.md#limits)

## Prüfung

Am 2026-12-20 gegen den Rohauszug geprüft. Es handelt sich um einen
Erfahrungsbericht eines Anbieterteams; Zahlen und Zuschreibungen sind
selbstberichtet und nicht unabhängig auditiert. Die ausdrückliche
Einschränkung der Autoren ist Teil des Belegs.

## Sichere Formulierung

„OpenAI berichtet, ein internes Produkt in fünf Monaten mit etwa einer Million
Codezeilen und rund 1.500 Pull Requests weitgehend von Codex habe schreiben
lassen. Die Autoren betonen, dass dies stark an ihre Repo-Struktur und ihr
Tooling gebunden ist und nicht ohne Weiteres übertragbar sei.“

## Grenzen

Ein Fall, ein Anbieter, keine unabhängige Prüfung. „0 Zeilen handgeschrieben“
oder Zeitersparnis sind Selbstauskünfte. Offen bleibt, wie sich
Architekturkohärenz über Jahre und in anderen Teams entwickelt. Die Zahlen sind
kein Benchmark und keine Prognose für eigene Vorhaben.
