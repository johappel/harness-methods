---
type: claim
id: icm-methode
titel: "ICM orchestriert mehrstufige Agentenarbeit durch Dateisystemstruktur statt durch Framework-Code"
status: geprueft
geprueft: 2026-12-20
beleglage: begrenzt
quellen: [icm-paper]
---
# ICM orchestriert mehrstufige Agentenarbeit durch Dateisystemstruktur

## Behauptung

Die Interpretable Context Methodology (ICM) ist eine Methode, die
Framework-Orchestrierung durch Dateisystemstruktur ersetzt: Nummerierte Ordner
repräsentieren Stufen, Markdown-Dateien tragen Prompts und Kontext für einen
einzelnen orchestrierenden Agenten, und lokale Skripte übernehmen mechanische
Arbeit. Auch delegierte Subaufgaben erhalten ihren Kontext aus derselben
Ordnerstruktur.

## Beleg

> Current approaches to AI agent orchestration typically involve building multi-agent frameworks that manage context passing, memory, error handling, and step coordination through code. These frameworks work well for complex, concurrent systems. But for sequential workflows where a human reviews output at each step, they introduce engineering overhead that the problem does not require. This paper presents Interpretable Context Methodology (ICM), a method that replaces framework-level orchestration with filesystem structure. Numbered folders represent stages. Plain markdown files carry the prompts and context that tell a single AI agent what role to play at each step. Local scripts handle the mechanical work that does not need AI at all. The result is a system where one agent, reading the right files at the right moment, does the work that would otherwise require a multi-agent framework. This approach applies ideas from Unix pipeline design, modular decomposition, multi-pass compilation, and literate programming to the specific problem of structuring context for AI agents. The protocol is open source under the MIT license.

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#abstract)

> This paper describes Interpretable Context Methodology (ICM), a method for orchestrating AI agent workflows using folder structure, markdown files, and local scripts. The central observation is straightforward: if the prompts and context for each stage of a workflow already exist as files in a well-organized folder hierarchy, you do not need a coordination framework to manage multiple specialized agents. You need one orchestrating agent that reads the right files at the right moment. The folder structure tells it what to do at each step, and if the agent delegates sub-tasks, the same folder structure determines what context those sub-agents receive. Local Python scripts handle the parts that do not need AI: fetching data, moving files, formatting output, sending emails.

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#delegation)

## Prüfung

Am 2026-12-20 gegen den Rohauszug der HTML-Fassung v2 geprüft. Das Abstract
nennt Methode, Stufen, Markdown-Kontext, lokale Skripte und den einzelnen
orchestrierenden Agenten; die Einleitung ergänzt, dass auch delegierte
Subaufgaben ihren Kontext aus derselben Ordnerstruktur beziehen. Die Aussage
beschreibt das vorgeschlagene Verfahren, nicht seine gemessene Wirkung.

## Sichere Formulierung

„Van Clief und McDermott beschreiben ICM als Methode, die
Framework-Orchestrierung durch Dateisystemstruktur ersetzt: nummerierte Ordner
als Stufen, Markdown-Dateien als Prompts und Kontext für einen orchestrierenden
Agenten, lokale Skripte für mechanische Arbeit. Auch delegierte Subaufgaben
beziehen ihren Kontext aus derselben Ordnerstruktur.“

## Grenzen

Die Aussage stützt sich auf die Selbstbeschreibung eines Preprints, nicht auf
eine unabhängige Untersuchung oder einen Wirksamkeitsvergleich. Sie sagt, wie
ICM laut seinen Autoren funktioniert, nicht wie gut es in anderen Kontexten
oder mit anderen Modellen funktioniert.
