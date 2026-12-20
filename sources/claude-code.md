---
type: source
key: claude-code
titel: "Best practices for Claude Code"
urheber: "Anthropic"
datum: 2026-12-19
quelle: https://code.claude.com/docs/en/best-practices
quelle_typ: anbieterdokumentation
status: geprueft
abgerufen: 2026-12-20
roh: raw/claude-code.md
---
# Claude Code – Best Practices

## Was die Quelle ist

Die offizielle Best-Practice-Dokumentation für Claude Code, abgerufen am
20. Dezember 2026. Sie beschreibt, wie Projektwissen, Prüfungen, Berechtigungen
und Regeln für einen Coding-Agenten wirksam werden. Genutzt wird der
[Rohauszug](raw/claude-code.md).

## Kernaussagen

- Natürlichsprachige Anweisungen sind nicht-deterministisch; Hooks, Deny-Regeln,
  Sandbox und CI werden vom Werkzeug erzwungen
  ([deterministic](raw/claude-code.md#deterministic),
  [non-deterministic](raw/claude-code.md#non-deterministic)).
- Was wie eine Präferenz behandelt werden darf, gehört in den Prompt; was immer
  gelten muss, in einen Hook oder eine gleichwertige mechanische Regel
  ([hook-vs-preference](raw/claude-code.md#hook-vs-preference)).
- Ein ausführbares Prüfsignal erlaubt dem Agenten, seine Arbeit selbst zu
  korrigieren; ohne es bleibt „sieht fertig aus“ die einzige Grundlage
  ([executable-check](raw/claude-code.md#executable-check)).
- Projektgedächtnis kurz halten und nur Dinge notieren, die der Agent nicht im
  Code finden kann; Regeln für Teilmengen des Repos nur dort laden
  ([short-memory](raw/claude-code.md#short-memory),
  [scoped-rules](raw/claude-code.md#scoped-rules)).

## Wo sie endet

Werkzeugdokumentation eines Anbieters, keine unabhängige Wirkungsprüfung. Die
Aussagen gelten für Claude Code in der Version der Momentaufnahme; andere Agenten
haben andere Mechanismen. Ein Hook verhindert nur, was er tatsächlich prüft.
Die Quelle belegt nicht, dass mehr Regeln automatisch bessere Software erzeugen.

## Verwandte Konzepte

- [03 Kontext-Kuratierung](../concepts/03_kontext-kuratierung.md)
- [07 Autonomiestufen](../concepts/07_autonomiestufen.md)
- [08 Ausführbare Prüfungen](../concepts/08_ausfuehrbare-pruefungen.md)
- [09 Deterministische Leitplanken](../concepts/09_deterministische-leitplanken.md)
- [10 Sicherheit als Pflichtprüfung](../concepts/10_sicherheit-als-pflichtpruefung.md)
