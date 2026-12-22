# Rohauszug – Agent Skills Specification

- Original: https://agentskills.io/specification
- Abgerufen: 2026-12-21 über eine Abrufhilfe (Lesewortlaut, nicht gegen den HTML-Quelltext abgeglichen)
- Art: gekürzter, wörtlicher Auszug; kein vollständiger Seitenspiegel
- Schreibweise: Hervorhebungen und Links entfernt; Wortlaut und Zeichensetzung beibehalten

## pflichtfelder

> | `name` | Yes | Max 64 characters. Lowercase letters, numbers, and hyphens only. Must not start or end with a hyphen. |
> | `description` | Yes | Max 1024 characters. Non-empty. Describes what the skill does and when to use it. |

> `name` field: Must be 1-64 characters. May only contain unicode lowercase alphanumeric characters (`a-z`, `0-9`) and hyphens (`-`). Must not start or end with a hyphen (`-`). Must not contain consecutive hyphens (`--`). Must match the parent directory name.

## verzeichnis

> A skill is a directory containing, at minimum, a `SKILL.md` file:

> skill-name/ ├── SKILL.md # Required: metadata + instructions ├── scripts/ # Optional: executable code ├── references/ # Optional: documentation ├── assets/ # Optional: templates, resources └── ... # Any additional files or directories

## ladestufen

> Agents load skills *progressively*, pulling in more detail only as a task calls for it. Skills should be structured to take advantage of this:

> 1. **Metadata** (~100 tokens): The `name` and `description` fields are loaded at startup for all skills
> 2. **Instructions** (< 5000 tokens recommended): The full `SKILL.md` body is loaded when the skill is activated
> 3. **Resources** (as needed): Files (e.g. those in `scripts/`, `references/`, or `assets/`) are loaded only when required
