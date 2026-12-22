---
type: claim
id: skills-als-ordner
titel: "Ein Agent-Skill ist ein Verzeichnis mit einer Pflichtdatei SKILL.md, deren Frontmatter die Felder name und description verlangt"
status: geprueft
geprueft: 2026-12-21
beleglage: begrenzt
quellen: [agentskills-spezifikation]
---
# Ein Skill ist ein Ordner mit SKILL.md

## Behauptung

Nach der Spezifikation ist ein Agent-Skill ein Verzeichnis, das mindestens eine
Datei `SKILL.md` enthält. Deren Frontmatter verlangt die Felder `name` und
`description` mit Zeichengrenzen. Optional sind die Verzeichnisse `scripts/`,
`references/` und `assets/`.

## Beleg

> A skill is a directory containing, at minimum, a `SKILL.md` file:

— [Rohauszug agentskills-spezifikation](../sources/raw/agentskills-spezifikation.md#verzeichnis)

> `name` field: Must be 1-64 characters.

— [Rohauszug agentskills-spezifikation](../sources/raw/agentskills-spezifikation.md#pflichtfelder)

## Prüfung

Am 2026-12-21 gegen den Rohauszug geprüft. Die Fragmente stimmen mit einem
zweiten Abruf der Seite überein; der HTML-Quelltext wurde nicht geprüft.

## Sichere Formulierung

Die Spezifikation definiert den Aufbau eines Skill-Ordners und die Pflichtfelder
der `SKILL.md`. Sie definiert nicht, wo Werkzeuge Skills suchen.

## Grenzen

Ein einzelner Standardtext ohne unabhängige Prüfung; `beleglage` ist daher
`begrenzt`. Herausgeber und Datum der Seite sind nicht ausgewiesen.
