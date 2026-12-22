---
type: source
key: agentskills-spezifikation
titel: "Agent Skills – Specification"
urheber: "agentskills.io (Herausgeber auf der Seite nicht ausgewiesen; Lücke)"
datum: unbekannt
quelle: https://agentskills.io/specification
quelle_typ: anbieterdokumentation
status: geprueft
abgerufen: 2026-12-21
roh: raw/agentskills-spezifikation.md
---
# Agent Skills – Specification – Quellennotiz

## Was die Quelle ist

Die Spezifikation des offenen Agent-Skills-Formats: Aufbau eines Skill-Ordners,
Pflichtfelder der `SKILL.md`, optionale Verzeichnisse und Ladestufen. Sie
beschreibt, was in einem Skill-Ordner steht, nicht, wo Clients ihn suchen. Der
[Rohauszug](raw/agentskills-spezifikation.md) enthält die Stellen zu
Pflichtfeldern, Verzeichnisstruktur und Ladestufen.

## Kernaussagen

- Ein Skill ist ein Verzeichnis mit mindestens einer `SKILL.md`; `name` und
  `description` sind Pflichtfelder mit Zeichengrenzen ([pflichtfelder](raw/agentskills-spezifikation.md#pflichtfelder)).
- Optional sind `scripts/`, `references/` und `assets/` ([verzeichnis](raw/agentskills-spezifikation.md#verzeichnis)).
- Geladen wird in drei Stufen ([ladestufen](raw/agentskills-spezifikation.md#ladestufen)).

## Wo sie endet

- Die Seite nennt kein Datum und keinen ausgewiesenen Herausgeber.
- Sie schreibt keinen Scan-Pfad vor; dafür sind die Client-Seiten nötig.
- Geprüft: Alle sechs Fragmente des Rohauszugs stimmen mit einem zweiten Abruf
  vom 2026-12-21 überein. Der HTML-Quelltext wurde nicht geprüft.

## Verwandte Konzepte

- [18 Skills-as-Folders](../concepts/18_skills-as-folders.md)
- [16 Interpretable Context Methodology (ICM)](../concepts/16_interpretable-context-methodology.md)
