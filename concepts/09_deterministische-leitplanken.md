---
type: concept
id: deterministische-leitplanken
titel: "09 Deterministische Leitplanken – Regeln, die nicht nur bitten"
cluster: qualitaet
reife: aufkommend
beleglage: mittel
status: aktuell
aktualisiert: 2026-12-20
quellen: [claude-code, dora-ai-capabilities, openai-harness]
---
# 09 Deterministische Leitplanken – Regeln, die nicht nur bitten

> **Kurz gesagt:** Was immer gelten muss, wird vom Werkzeug erzwungen – nicht
> nur im Prompt freundlich darum gebeten.

## Worum es geht

Die Claude-Code-Dokumentation unterscheidet natürlichsprachige Anweisungen von
mechanisch erzwungenen Regeln. Ein Prompt, eine `CLAUDE.md` oder eine Skill
bleibt eine Bitte an das Modell; ein Hook, eine Deny-Regel, eine Sandbox oder
eine Branch-Protection wird vom Werkzeug durchgesetzt
([Quelle](../sources/claude-code.md#kernaussagen)). Die praktische Faustregel:
Wenn eine Regel trotz Betonung wiederholt verletzt wird, gehört sie in einen
Hook. Wenn eine Regel nur eine Vorliebe ist, darf der Agent situational
entscheiden. Gute Leitplanken kanalisieren Autonomie, statt sie pauschal zu verbieten.

## So setzt man es um

1. **Harte Regeln benennen:** Zum Beispiel: keine Änderungen an generiertem
   Client-Code, keine Commits von Geheimnissen, Pflicht-Tests vor dem Merge,
   kein Schreibzugriff auf Produktion, keine neuen Abhängigkeiten ohne Freigabe.
2. **Mechanisch verankern:** Verbotene Dateien und Befehle per Deny-Regel oder
   Sandbox sperren; Formatierung, Tests und Prüfungen als Hooks oder
   CI-Pflichtprüfungen ausführen; Merges in geschützte Branches an Freigaben binden.
3. **Gute Fehlermeldungen liefern:** Die Leitplanke soll sagen, was fehlt und
   wie die Reparatur aussieht, damit der Agent im zulässigen Raum weiterarbeiten kann.
4. **Weiche Präferenzen getrennt halten:** Stilvorlieben und situationsabhängige
   Entscheidungen bleiben als kurze Anleitung oder Skill erhalten. Regeln
   regelmäßig prüfen: Blockieren sie legitime Arbeit, sind sie zu eng oder falsch.

## Wo es endet

Kein Hook und keine Sandbox erzwingt semantische Qualität, Produktrichtigkeit
oder alle denkbaren Sicherheitsrisiken. Zu viele harte Regeln erzeugen Reibung
und Ausnahmen; jede Regel braucht selbst Pflege. Die konkreten Mechanismen sind
werkzeugspezifisch. DORA betont zudem, dass klare Spielregeln und gute interne
Plattformen nötig sind, damit Leitplanken wirksam werden
([Quelle](../sources/dora-ai-capabilities.md#kernaussagen)).

## Belege und Verbindungen

- [Quelle: Claude Code Best Practices](../sources/claude-code.md) · [DORA AI Capabilities Model](../sources/dora-ai-capabilities.md) · [OpenAI Harness Engineering](../sources/openai-harness.md)
- [07 Autonomiestufen](07_autonomiestufen.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [10 Sicherheit als Pflichtprüfung](10_sicherheit-als-pflichtpruefung.md) · [06 Architektur-Invarianten](06_architektur-invarianten.md) · [18 Skills-as-Folders](18_skills-as-folders.md)
