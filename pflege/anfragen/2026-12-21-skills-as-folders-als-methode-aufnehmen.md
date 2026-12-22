---
type: pflege-auftrag
id: 2026-12-21-skills-as-folders-als-methode-aufnehmen
titel: "Skills-as-Folders als Methode aufnehmen"
status: eingegangen
erstellt: 2026-12-21
ausloeser: "Nutzer-Auftrag im Chat am 2026-12-21: Skills-as-Folders als Methode aufnehmen. Grundlage ist ein eingefügter deutschsprachiger Text über Skills-as-Folders (Claude Agent SDK, SKILL.md, Marketing-Skills), den der Nutzer selbst eingefügt hat, und die Frage, wie sich das von ICM unterscheidet."
betroffen: []
---
# Pflegeauftrag: Skills-as-Folders als Methode aufnehmen

## Auslöser und Beobachtung

Der Nutzer hat im Chat einen Text über „Skills-as-Folders“ eingefügt: Statt
Code oder JSON-Pipelines werden Fähigkeiten als Ordner mit `SKILL.md` und
Skripten abgelegt (offener Agent-Skills-Standard, Nutzung über das Claude
Agent SDK). Der Text nennt Beispiele wie `brand-voice/SKILL.md` und das
Community-Paket `marketingskills`, und verweist auf Anbieterdokumentation
(platform.claude.com, code.claude.com) sowie ein Video.

Im Chat wurde geklärt: Skills sind wiederverwendbare Fähigkeiten ohne festen
Ablauf; ICM ([Konzept 16](../../concepts/16_interpretable-context-methodology.md))
ist dagegen eine Ordnerstruktur für sequenzielle Workflows mit Stufenverträgen
und Übergaben. Beispiel aus dem Gespräch: ein Skill für PR-Texte und Medien
für mehrere Kanäle ohne festen Ablauf; wird daraus ein Ablauf mit Freigaben,
passt ICM. Die Abgrenzung ist im Chat, nicht in einer Quelle belegt.

Quellen für diesen Auftrag: nur der eingefügte Text des Nutzers. Die verlinkten
Seiten wurden nicht abgerufen.

## Gewünschte Wirkung

- Eine Quelle, die den eingefügten Text als Anbieter- bzw. Erfahrungsdarstellung
  erschließt. Ihre Grenzen (Anbieterinteresse, Hype-Sprache, nicht abgerufene
  Links) sind ausdrücklich zu nennen.
- Ein Claim, der nur belegt, was der Text tatsächlich sagt (z. B. Dateiformat
  und Nutzungsweg), nicht den Nutzen-Hype.
- Ein Konzept „Skills-as-Folders“ mit der Abgrenzung gegen ICM (Fähigkeit statt
  Ablauf, Auslösung über Beschreibung statt Stufenreihenfolge), Verweis auf
  [Konzept 16 ICM](../../concepts/16_interpretable-context-methodology.md) und
  [Konzept 09 Leitplanken](../../concepts/09_deterministische-leitplanken.md),
  wo Skills bereits genannt werden.
- Beziehungsregister: typisierte Zeile(n) zu ICM, falls inhaltlich begründet.

Ausdrücklich nicht: keine Neustrukturierung bestehender Konzepte, keine
Übernahme der Marketing-Beispiele als Belege, keine Aussage über messbaren
Nutzen, keine Veröffentlichung von Pfaden oder persönlichen Daten.

## Bekannte betroffene Dateien

- `sources/<neuer-key>.md` und `sources/raw/<neuer-key>.md` (neu)
- `claims/<neue-claims>.md` (neu)
- `concepts/NN_skills-as-folders.md` (neu, nächste freie Nummer)
- `_meta/beziehungen.md` (ggf. neue Zeilen zu Konzept 16)
- `concepts/16_interpretable-context-methodology.md` nur, wenn die
  Abgrenzung dort eine Verlinkung braucht

## Grenzen

- Freigabe durch den Menschen über das Entscheidungsblatt (A/B/C). Der
  analysierende Agent gibt nichts selbst frei.
- Nur der eingefügte Text als Quellenbasis; keine Nachrecherche in dieser Stufe.
- Wenn die Analyse die Einordnung als Quelle für unzureichend hält, kann sie
  stattdessen nur ein Konzept mit Verweis auf den Nutzer-Auftrag vorschlagen,
  und das muss begründet werden.
