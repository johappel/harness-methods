# Rohauszug – Effective context engineering for AI agents

- Original: https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
- Abgerufen: 2026-12-20
- Art: gekürzter, wörtlicher Auszug; kein vollständiger Seitenspiegel
- Schreibweise: Hervorhebungen, Links und Bildunterschriften entfernt; Wortlaut und Zeichensetzung beibehalten

## attention-budget

> Context, therefore, must be treated as a finite resource with diminishing marginal returns.

## context-rot

> As the number of tokens in the context window increases, the model’s ability to accurately recall information from that context decreases.

## smallest-set

> Given that LLMs are constrained by a finite attention budget, good context engineering means finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome.

## right-altitude

> The optimal altitude strikes a balance: specific enough to guide behavior effectively, yet flexible enough to provide the model with strong heuristics to guide behavior.

## long-horizon

> Compaction maintains conversational flow for tasks requiring extensive back-and-forth; Note-taking excels for iterative development with clear milestones; Multi-agent architectures handle complex research and analysis where parallel exploration pays dividends.
