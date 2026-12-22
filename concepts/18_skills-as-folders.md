---
type: concept
id: skills-as-folders
titel: "18 Skills-as-Folders – Wiederkehrende Fähigkeiten als Ordner, ohne festen Ablauf"
cluster: arbeitsweise
reife: aufkommend
beleglage: begrenzt
status: aktuell
aktualisiert: 2026-12-21
quellen: [agentskills-spezifikation, agentskills-client-implementation, claude-code-skills, skills-as-folders]
---
# 18 Skills-as-Folders – Wiederkehrende Fähigkeiten als Ordner, ohne festen Ablauf

> **Kurz gesagt:** Eine wiederkehrende Fähigkeit liegt als Ordner mit einer
> `SKILL.md` vor und wird vom Agenten geladen, wenn ihre Beschreibung zur Aufgabe
> passt. Der Ordner ist kein Schritt in einem Ablauf.

## Worum es geht

Ein Skill beantwortet eine wiederkehrende Frage, etwa wie ein Text für mehrere
Kanäle aufbereitet wird. Er hängt an keiner Reihenfolge. Die Spezifikation
verlangt nur eine `SKILL.md` mit den Feldern `name` und `description`
([Beleg: Skill als Ordner](../claims/skills-als-ordner.md)). Optional kommen
Skripte, Referenzen und Vorlagen hinzu. Der Agent lädt zuerst die Beschreibung
und den Body nur bei Bedarf ([Beleg: Ladestufen](../claims/skills-laden-stufen.md)).

Die Idee ist nicht, dass Skills Abläufe ersetzen. Sie sind das Werkzeug für eine
einzelne Fähigkeit. Die Abgrenzung zu [ICM](16_interpretable-context-methodology.md)
liegt darin: ICM legt Reihenfolge, Übergaben und Prüfstellen in die Ordnerstruktur;
ein Skill legt nur eine Fähigkeit ab.

## So setzt man es um

1. Die wiederkehrende Fähigkeit benennen und einen Ordner anlegen, dessen Name
   dem `name`-Feld entspricht (Kleinbuchstaben, Bindestriche).
2. In `SKILL.md` die `description` so schreiben, dass sie sagt, was der Skill
   tut und wann er genutzt wird. Sie entscheidet, ob der Agent den Skill lädt.
3. Den Body als Schritt-für-Schritt-Anleitung halten, unter 500 Zeilen, und
   Referenzen in eigene Dateien auslagern.
4. Ausgabe nicht in den Skill-Ordner schreiben, sondern in einen Arbeitsordner
   des Projekts. Der Skill ist Anleitung, keine Ablage.
5. Für mehrere Werkzeuge den Pfad `.agents/skills/` nutzen. Claude Code liest
   laut seiner Dokumentation `.claude/skills/`; dort braucht es eine Kopie oder
   einen Link ([Beleg: Pfade](../claims/skills-pfade.md)).

## Wo es endet

- **Kein Ablauf:** Sobald Schritte mit Freigaben folgen, wird aus dem Skill ein
  Workflow. Dann passt eher eine Stufenstruktur wie in ICM.
- **Keine Garantie:** Die `SKILL.md` ist Anweisung, keine Sperre. Ein Skill mit
  Skripten braucht mechanische Grenzen ([09 Leitplanken](09_deterministische-leitplanken.md)).
- **Veröffentlichung:** Ein Skill, der Entwürfe für öffentliche Kanäle erzeugt,
  liefert Dateien. Die Freigabe vor dem Versand bleibt beim Menschen
  ([11 Menschliche Verantwortung](11_menschliche-verantwortung.md)).
- **Aufwand:** Der Behauptung, Skills ließen sich ohne Framework pflegen, fehlt
  eine Messung ([Claim: Zero Boilerplate](../claims/skills-zero-boilerplate.md)).
- **Portabilität:** Das Format ist offen beschrieben. Welches Werkzeug welchen
  Pfad liest, ist nur für Claude Code belegt, und auch dort nur für den gelesenen
  Teil der Dokumentation.

## Belege und Verbindungen

- [Beleg: Skill als Ordner](../claims/skills-als-ordner.md) · [Beleg: Ladestufen](../claims/skills-laden-stufen.md) · [Beleg: Pfade](../claims/skills-pfade.md) · [Beleg: Zero Boilerplate](../claims/skills-zero-boilerplate.md)
- [Quelle: Agent Skills – Specification](../sources/agentskills-spezifikation.md) · [Quelle: Adding skills support](../sources/agentskills-client-implementation.md) · [Quelle: Claude Code – Skills](../sources/claude-code-skills.md) · [Quelle: eingefügter Text](../sources/skills-as-folders.md)
- Verwandte Konzepte: [16 Interpretable Context Methodology (ICM)](16_interpretable-context-methodology.md) · [03 Kontext-Kuratierung](03_kontext-kuratierung.md) · [09 Deterministische Leitplanken](09_deterministische-leitplanken.md) · [11 Menschliche Verantwortung](11_menschliche-verantwortung.md)
