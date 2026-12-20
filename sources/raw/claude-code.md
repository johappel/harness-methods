# Rohauszug – Best practices for Claude Code

- Original: https://code.claude.com/docs/en/best-practices
- Abgerufen: 2026-12-20
- Art: gekürzter, wörtlicher Auszug; kein vollständiger Seitenspiegel
- Schreibweise: Seitennavigation, Hervorhebungen und eingebettete Beispiele entfernt; Wortlaut und Zeichensetzung beibehalten

## non-deterministic

> Non-deterministic: you write the instruction, and Claude (the model) reads it. This can be your prompt, `CLAUDE.md`, or a skill. The model then decides what to do with this information. It usually follows your commands, and current models are good at understanding your intent without much context, but there’s no guarantee that it’ll follow your instructions.

## deterministic

> Deterministic: you configure the instruction, and Claude Code (the harness) has to execute this. This can be a hook, a deny rule, or a managed setting. Claude Code applies this every time, no matter what the model decided to do.

## hook-vs-preference

> If you keep adding emphasis to a `CLAUDE.md` line and Claude still misses it, that’s a sign the line belongs in a hook. The reverse holds too: if you have hooks for things that are only preferences, delete them and let Claude decide.

## executable-check

> Claude stops when the work looks done. If it has nothing to run that tells it whether the work actually is done, “looks done” is all it has to go on.

> Give Claude something it can run that comes back pass or fail. Once it has that, it can keep going on its own and you don’t have to watch.

## short-memory

> Only write down what Claude can’t find by reading the repo, or what it would otherwise spend time rediscovering every session.

> A `CLAUDE.md` that passes that test stays short:

## scoped-rules

> If a rule only matters in one part of the codebase, put it in `.claude/rules/` with a `paths:` filter so it only loads when Claude is actually working there.
