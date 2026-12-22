---
type: claim
id: skills-pfade
titel: "Die Client-Seite empfiehlt .agents/skills/ als clientübergreifende Konvention; Claude Code nennt in seiner Skills-Dokumentation nur .claude/skills/"
status: geprueft
geprueft: 2026-12-21
beleglage: begrenzt
quellen: [agentskills-client-implementation, claude-code-skills]
---
# Skill-Ordner: Konvention und Claude-Code-Pfad

## Behauptung

Die Client-Implementierungs-Seite des agentskills-Standards empfiehlt neben dem
nativen Client-Ordner `.agents/skills/` als clientübergreifende Konvention. Die
Skills-Dokumentation von Claude Code nennt als Ladeorte `.claude/skills/`,
Plugin-Verzeichnisse und `--add-dir`; `.agents/skills/` nennt sie nicht.

## Beleg

> The `.agents/skills/` paths have emerged as a widely-adopted convention for cross-client skill sharing.

— [Rohauszug agentskills-client-implementation](../sources/raw/agentskills-client-implementation.md#verzeichnisse)

> Project | `.claude/skills/<skill-name>/SKILL.md` | Sessions in this repository.

— [Rohauszug claude-code-skills](../sources/raw/claude-code-skills.md#speicherorte)

## Prüfung

Am 2026-12-21 gegen die Rohauszüge geprüft; zweiter Abruf stimmt überein (bei
der Claude-Code-Seite nur für den gelesenen Teil), HTML-Quelltext nicht geprüft.

## Sichere Formulierung

Die Client-Seite empfiehlt `.agents/skills/`. In der Skills-Dokumentation von
Claude Code findet sich dieser Pfad nicht. Ob Claude Code ihn trotzdem liest,
ist aus den Quellen nicht entscheidbar.

## Grenzen

„Nicht genannt“ ist kein Beleg dafür, dass ein Werkzeug einen Pfad nicht liest.
Die Claude-Code-Seite wurde nach etwa 40 % abgeschnitten. Welche anderen Werkzeuge
`.agents/skills/` lesen, ist hier nicht belegt.
