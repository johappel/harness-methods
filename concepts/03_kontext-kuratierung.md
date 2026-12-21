---
type: concept
id: kontext-kuratierung
titel: "03 Kontext-Kuratierung – Wenige starke Signale"
cluster: richtung
reife: aufkommend
beleglage: mittel
status: aktuell
aktualisiert: 2026-12-20
quellen: [anthropic-context, claude-code, openai-harness]
---
# 03 Kontext-Kuratierung – Wenige starke Signale

> **Kurz gesagt:** Ein Agent arbeitet mit dem, was in seinem Kontext steht.
> Guter Kontext ist klein, aktuell, aufgabenbezogen und über verlässliche
> Verweise erschließbar – nicht eine möglichst große Textsammlung.

## Worum es geht

Kontext umfasst mehr als den Prompt: Systemanweisungen, Werkzeuge, Beispiele,
Dateien, Gesprächsverlauf und abgerufene Daten. Anthropic beschreibt ihn als
endliche Aufmerksamkeitsressource, deren Treffsicherheit mit wachsendem Umfang
abnehmen kann; das Leitprinzip lautet deshalb, die kleinste Menge hochsignaler
Tokens zu wählen, die die Aufgabe trägt
([Claim](../claims/kontext-ist-endlich.md)). Kuratieren heißt auswählen und
verlinken: Was der Agent im Repository selbst finden kann, muss nicht im
Einstiegstext stehen. Was nur im Kopf des Teams existiert, muss dagegen
schriftlich und auffindbar werden.

## So setzt man es um

1. **Kurze Einstiegskarte:** `AGENTS.md` oder eine gleichwertige Datei nennt
   Zweck, wichtige Pfade, Verifikationsbefehle und Regeln – keine Enzyklopädie.
2. **Aufgabenvertrag schreiben:** Ziel, Abnahmekriterien, relevante Dateien,
   harte Grenzen und Definition von „fertig“ gehören in den aktuellen Auftrag.
3. **Regeln scoped halten:** Bereichsspezifische Regeln nur laden, wenn dort
   gearbeitet wird; lange Verfahren als bei Bedarf abrufbare Anleitung ablegen.
4. **Auf Verweise setzen:** Dateipfade, stabile Links und Suchwerkzeuge statt
   kopierter Textblöcke. Der Agent holt Details gerade rechtzeitig nach.
5. **Nach Meilensteinen ausmisten:** Verdichtete Notizen, Entscheidungsprotokoll
   und klare nächste Schritte außerhalb des Kontexts sichern; Veraltetes entfernen.

## Wo es endet

„Klein“ ist kein Selbstzweck: Zu wenig Kontext führt zu Annahmen, falschen
Mustern oder erfundenen Schnittstellen. „Kleinste Menge“ meint die kleinste
vollständige, nicht die kürzeste Nachricht. Just-in-time-Abruf benötigt
funktionierende Werkzeuge, gute Namen und eine navigierbare Struktur. Die
Belege sind überwiegend Anbieter- und Praxisliteratur; sie ersetzen keine
Messung auf der eigenen Aufgabe.

## Belege und Verbindungen

- [Claim: Kontext ist endlich](../claims/kontext-ist-endlich.md)
- [Quelle: Anthropic – Effective context engineering](../sources/anthropic-context.md) · [Claude Code Best Practices](../sources/claude-code.md) · [OpenAI Harness Engineering](../sources/openai-harness.md)
- [04 Repository als Gedächtnis](04_repo-als-gedaechtnis.md) · [02 Spec-first](02_spec-first.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [15 Agenten-Schwärme](15_agenten-schwaerme.md) · [17 LLM-Wiki](17_llm-wiki.md)
