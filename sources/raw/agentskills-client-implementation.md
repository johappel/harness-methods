# Rohauszug – Agent Skills: Adding skills support

- Original: https://agentskills.io/client-implementation/adding-skills-support
- Abgerufen: 2026-12-21 über eine Abrufhilfe (Lesewortlaut, nicht gegen den HTML-Quelltext abgeglichen)
- Art: gekürzter, wörtlicher Auszug; kein vollständiger Seitenspiegel
- Schreibweise: Hervorhebungen und Links entfernt; Wortlaut und Zeichensetzung beibehalten

## verzeichnisse

> **Project-level** (relative to the working directory): Skills specific to a project or repository.

> **User-level** (relative to the home directory): Skills available across all projects for a given user.

> Within each scope, consider scanning both a **client-specific directory** and the **`.agents/skills/` convention**:

> Project | `<project>/.agents/skills/` | Cross-client interoperability
> User | `~/.agents/skills/` | Cross-client interoperability

> The `.agents/skills/` paths have emerged as a widely-adopted convention for cross-client skill sharing. While the Agent Skills specification does not mandate where skill directories live (it only defines what goes inside them), scanning `.agents/skills/` means skills installed by other compliant clients are automatically visible to yours, and vice versa.

## vorrang

> When two skills share the same `name`, apply a deterministic precedence rule.

> The universal convention across existing implementations: **project-level skills override user-level skills.**

> Within the same scope (...), either first-found or last-found is acceptable — pick one and be consistent. Log a warning when a collision occurs so the user knows a skill was shadowed.
