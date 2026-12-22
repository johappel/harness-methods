---
type: claim
id: skills-laden-stufen
titel: "Agent-Skills sollen in drei Stufen geladen werden: Metadaten beim Start, Anweisungen bei Aktivierung, Ressourcen bei Bedarf"
status: geprueft
geprueft: 2026-12-21
beleglage: begrenzt
quellen: [agentskills-spezifikation]
---
# Skills werden stufenweise geladen

## Behauptung

Die Spezifikation beschreibt drei Ladestufen (progressive disclosure):
`name` und `description` aller Skills beim Start, der Body der `SKILL.md` bei
Aktivierung, Dateien aus `scripts/`, `references/` und `assets/` nur bei Bedarf.

## Beleg

> Agents load skills *progressively*, pulling in more detail only as a task calls for it.

— [Rohauszug agentskills-spezifikation](../sources/raw/agentskills-spezifikation.md#ladestufen)

> Resources (as needed): Files (e.g. those in `scripts/`, `references/`, or `assets/`) are loaded only when required

— [Rohauszug agentskills-spezifikation](../sources/raw/agentskills-spezifikation.md#ladestufen)

## Prüfung

Am 2026-12-21 gegen den Rohauszug geprüft; zweiter Abruf stimmt überein, HTML-Quelltext nicht geprüft.

## Sichere Formulierung

Die Spezifikation empfiehlt, Skills so zu gliedern, dass sie stufenweise geladen
werden können. Ob ein bestimmtes Werkzeug so lädt, ist damit nicht belegt.

## Grenzen

Die Zahlen (etwa 100 Tokens, unter 5000 Tokens) sind Empfehlungen der Seite,
keine Messung. Anbieterdokumentation ohne unabhängige Prüfung.
