# Rohauszug – OpenAI Agents SDK, Handoffs

- Original: https://openai.github.io/openai-agents-python/handoffs/
- Abgerufen: 2026-12-21
- Art: gekürzter, wörtlicher Auszug; kein vollständiger Seitenspiegel
- Schreibweise: Hervorhebungen und Links entfernt; Wortlaut und Zeichensetzung beibehalten. Die Seite nennt kein Datum und keine SDK-Version. Die Passagen wurden am 2026-12-21 gegen den Volltext geprüft.

## definition

> Handoffs allow an agent to delegate tasks to another agent.

## verlauf

> When a handoff occurs, it's as though the new agent takes over the conversation, and gets to see the entire previous conversation history.

## input-filter

> An input filter is a function that receives the existing input via a HandoffInputData dataclass, and must return a new HandoffInputData.

## grenze

> Handoffs stay within a single run.

## prompt

> To make sure that LLMs understand handoffs properly, we recommend including information about handoffs in your agents.
