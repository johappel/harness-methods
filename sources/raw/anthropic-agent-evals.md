# Rohauszug – Demystifying evals for AI agents

- Original: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Abgerufen: 2026-12-22
- Art: gekürzter, wörtlicher Auszug; kein vollständiger Seitenspiegel
- Schreibweise: Hervorhebungen und Links entfernt; Wortlaut und Zeichensetzung beibehalten

## start-small

> In reality, 20-50 simple tasks drawn from real failures is a great start.

## regression

> Regression evals ask, “Does the agent still handle all the tasks it used to?” and should have a nearly 100% pass rate.

## isolation

> Each trial should be “isolated” by starting from a clean environment.

## outcome

> The outcome is the final state in the environment at the end of the trial.

## limits

> A complete picture includes production monitoring, user feedback, A/B testing, manual transcript review, and systematic human evaluation.
