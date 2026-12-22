# Rohauszug – Claude Code: Skills

- Original: https://code.claude.com/docs/en/skills
- Abgerufen: 2026-12-21 über eine Abrufhilfe (Lesewortlaut, nicht gegen den HTML-Quelltext abgeglichen). Die Seite wurde nach etwa 40.000 von 109.715 Zeichen abgeschnitten; die Tabelle stammt aus dem gelesenen Teil.
- Art: gekürzter, wörtlicher Auszug; kein vollständiger Seitenspiegel
- Schreibweise: Links und Zusatzsätze gekürzt, mit […] markiert

## speicherorte

> Claude uses skills when relevant, or you can invoke one directly with `/skill-name`.

> Location | Path | Loads in
> Personal | `~/.claude/skills/<skill-name>/SKILL.md` | All your projects on this machine, but not […]
> Project | `.claude/skills/<skill-name>/SKILL.md` | Sessions in this repository. […] Commit it so your team gets it too
> Nested | `<subdir>/.claude/skills/<skill-name>/SKILL.md` | Sessions started in or below `<subdir>`. […]
> Additional directory | `.claude/skills/<skill-name>/SKILL.md` in a directory you pass with `--add-dir` | That session. […]
> Plugin | `<plugin>/skills/<skill-name>/SKILL.md` | Wherever the […] plugin is enabled, as `/plugin-name:skill-name`

## beschreibung

> the `description` helps Claude decide when to load the skill automatically.
