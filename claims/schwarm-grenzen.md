---
type: claim
id: schwarm-grenzen
titel: "Anthropic nennt gemeinsamen Kontext und viele Abhängigkeiten als Hindernisse für Mehr-Agenten-Systeme und hält die meisten Coding-Aufgaben für weniger parallelisierbar als Recherche"
status: geprueft
geprueft: 2026-12-20
beleglage: begrenzt
quellen: [anthropic-multiagent]
---
# Grenzen von Mehr-Agenten-Systemen nach Anthropic

## Behauptung

Nach Anthropics Darstellung sind Aufgaben, die gemeinsamen Kontext oder viele
Abhängigkeiten zwischen Agenten erfordern, derzeit schlecht für
Mehr-Agenten-Systeme geeignet. Die meisten Coding-Aufgaben böten weniger
wirklich parallelisierbare Teile als Recherche; LLM-Agenten seien noch nicht
gut darin, in Echtzeit zu koordinieren und zu delegieren. Als gut geeignet
nennt der Beitrag Aufgaben mit starker Parallelisierung, großem
Informationsumfang und vielen komplexen Werkzeugen. Mehr-Agenten-Systeme
gingen zudem mit rasch wachsender Koordinationskomplexität einher.

## Beleg

> Further, some domains that require all agents to share the same context or involve many dependencies between agents are not a good fit for multi-agent systems today.

— [Rohauszug Anthropic Multi-Agent Research](../sources/raw/anthropic-multiagent.md#grenzen)

> For instance, most coding tasks involve fewer truly parallelizable tasks than research, and LLM agents are not yet great at coordinating and delegating to other agents in real time.

— [Rohauszug Anthropic Multi-Agent Research](../sources/raw/anthropic-multiagent.md#grenzen)

> We’ve found that multi-agent systems excel at valuable tasks that involve heavy parallelization, information that exceeds single context windows, and interfacing with numerous complex tools.

— [Rohauszug Anthropic Multi-Agent Research](../sources/raw/anthropic-multiagent.md#eignung)

> Multi-agent systems have key differences from single-agent systems, including a rapid growth in coordination complexity.

— [Rohauszug Anthropic Multi-Agent Research](../sources/raw/anthropic-multiagent.md#koordination)

## Prüfung

Am 2026-12-20 gegen den Rohauszug des Anthropic-Engineeringbeitrags geprüft.
Die beiden ersten Zitate unterscheiden zwei Punkte: gemeinsamer Kontext bzw.
Abhängigkeiten als Eignungsgrenze und Coding als Beispiel für geringere
Parallelisierbarkeit. Der Beitrag setzt die meisten Coding-Aufgaben nicht mit
der erstgenannten Gruppe gleich. Die Zeitwörter „today“ und „yet“ sind
Teil der Aussage.

## Sichere Formulierung

„Anthropic beschreibt für sein Research-System: Aufgaben mit gemeinsamem
Kontext oder vielen Abhängigkeiten zwischen Agenten seien derzeit schlecht
geeignet; die meisten Coding-Aufgaben hätten weniger wirklich parallelisierbare
Teile als Recherche. Als gut geeignet nennt der Beitrag Aufgaben mit starker
Parallelisierung, großem Informationsumfang und vielen komplexen Werkzeugen.
Zudem steige die Koordinationskomplexität rasch.“

## Grenzen

Ein Anbieter-Praxisbericht über ein Rechercheprodukt, keine unabhängige
Messung. Die Aussage zu Coding ist eine Einschätzung des Anbieterteams, keine
Studie zur Parallelisierbarkeit von Softwarearbeit. „today“ und „yet“ machen
die Aussage zeitgebunden.
