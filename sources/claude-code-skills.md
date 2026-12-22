---
type: source
key: claude-code-skills
titel: "Claude Code – Skills"
urheber: "Anthropic (Claude-Code-Dokumentation)"
datum: unbekannt
quelle: https://code.claude.com/docs/en/skills
quelle_typ: anbieterdokumentation
status: geprueft
abgerufen: 2026-12-21
roh: raw/claude-code-skills.md
---
# Claude Code – Skills – Quellennotiz

## Was die Quelle ist

Die Dokumentation von Claude Code zu Skills: Ladeorte, Auslösung und Frontmatter.
Der [Rohauszug](raw/claude-code-skills.md) enthält die Tabelle der Ladeorte und den
Satz zur automatischen Auslösung.

## Kernaussagen

- Claude Code lädt Skills aus `.claude/skills/` (persönlich, Projekt, verschachtelt,
  `--add-dir`) und aus Plugins ([speicherorte](raw/claude-code-skills.md#speicherorte)).
- Die Beschreibung entscheidet, wann ein Skill automatisch geladen wird ([beschreibung](raw/claude-code-skills.md#beschreibung)).
- `.agents/skills/` wird auf der Seite nicht genannt.

## Wo sie endet

- Die Seite nennt kein Datum.
- Der Abruf wurde nach etwa 40 % des Seitentextes abgeschnitten. Aussagen aus dem
  abgeschnittenen Teil sind hier nicht belegt.
- Geprüft: Alle fünf Fragmente des Rohauszugs stimmen mit einem zweiten Abruf
  vom 2026-12-21 überein (der Abruf ist auch hier nur teilweise). Der HTML-Quelltext wurde nicht geprüft.
- „Nicht genannt“ ist kein Beweis, dass Claude Code `.agents/skills/` nicht liest.

## Verwandte Konzepte

- [18 Skills-as-Folders](../concepts/18_skills-as-folders.md)
