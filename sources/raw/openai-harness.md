# Rohauszug – Harness engineering

- Original: https://openai.com/index/harness-engineering/
- Abgerufen: 2026-12-20
- Art: gekürzter, wörtlicher Auszug; kein vollständiger Seitenspiegel
- Schreibweise: Hervorhebungen, Links, Bilder und Codeblöcke entfernt; Wortlaut und Zeichensetzung beibehalten

## humans-steer

> Humans steer. Agents execute.

## case-numbers

> We estimate that we built this in about 1/10th the time it would have taken to write the code by hand.

> Five months later, the repository contains on the order of a million lines of code across application logic, infrastructure, tooling, documentation, and internal developer utilities. Over that period, roughly 1,500 pull requests have been opened and merged with a small team of just three engineers driving Codex. This translates to an average throughput of 3.5 PRs per engineer per day, and surprisingly the throughput has increased as the team has grown to now seven engineers.

## map-not-manual

> One of the earliest lessons we learned was simple: give Codex a map, not a 1,000-page instruction manual.

> We tried the “one big AGENTS.md” approach. It failed in predictable ways:

> Instead of treating AGENTS.md as the encyclopedia, we treat it as the table of contents.

## repo-memory

> The repository’s knowledge base lives in a structured docs/ directory treated as the system of record.

## golden-principles

> Instead, we started encoding what we call “golden principles” directly into the repository and built a recurring cleanup process.

> Technical debt is like a high-interest loan: it’s almost always better to pay it down continuously in small increments than to let it compound and tackle it in painful bursts.

## invariants

> By enforcing invariants, not micromanaging implementations, we let agents ship fast without undermining the foundation.

> Agents are most effective in environments with strict boundaries and predictable structure, so we built the application around a rigid architectural model.

## limits

> This behavior depends heavily on the specific structure and tooling of this repository and should not be assumed to generalize without similar investment—at least, not yet.

> What we don’t yet know is how architectural coherence evolves over years in a fully agent-generated system.
