---
type: source
key: agentskills-client-implementation
titel: "Agent Skills – Adding skills support (Client-Implementierung)"
urheber: "agentskills.io (Herausgeber auf der Seite nicht ausgewiesen; Lücke)"
datum: unbekannt
quelle: https://agentskills.io/client-implementation/adding-skills-support
quelle_typ: anbieterdokumentation
status: geprueft
abgerufen: 2026-12-21
roh: raw/agentskills-client-implementation.md
---
# Agent Skills – Adding skills support – Quellennotiz

## Was die Quelle ist

Eine Anleitung für Werkzeuge, die Skills laden wollen. Sie beschreibt Scan-Pfade
je Geltungsbereich, eine Konvention für geteilte Skills und den Umgang mit
Namenskollisionen. Der [Rohauszug](raw/agentskills-client-implementation.md) enthält
die Stellen zu Verzeichnissen und Vorrang.

## Kernaussagen

- Je Geltungsbereich (Projekt, Benutzer) werden zwei Pfade empfohlen: der native
  Ordner des Clients und `.agents/skills/` ([verzeichnisse](raw/agentskills-client-implementation.md#verzeichnisse)).
- Projektebene überschreibt Benutzerebene; bei Kollision soll gewarnt werden ([vorrang](raw/agentskills-client-implementation.md#vorrang)).

## Wo sie endet

- Die Seite ist eine Empfehlung an Client-Entwickler, keine Pflicht für Nutzer.
- Sie nennt kein Datum und keinen ausgewiesenen Herausgeber.
- Welche Werkzeuge `.agents/skills/` tatsächlich lesen, steht hier nicht; das
  muss die Dokumentation des jeweiligen Werkzeugs belegen.
- Geprüft: Alle vier Fragmente des Rohauszugs stimmen mit einem zweiten Abruf
  vom 2026-12-21 überein. Der HTML-Quelltext wurde nicht geprüft.

## Verwandte Konzepte

- [18 Skills-as-Folders](../concepts/18_skills-as-folders.md)
