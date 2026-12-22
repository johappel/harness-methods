---
type: concept
id: repo-als-gedaechtnis
titel: "04 Repository als Gedächtnis – Wissen versionieren"
cluster: arbeitsweise
reife: aufkommend
beleglage: mittel
status: aktuell
aktualisiert: 2026-12-22
quellen: [openai-harness, claude-code, spec-kit]
---
# 04 Repository als Gedächtnis – Wissen versionieren

> **Kurz gesagt:** Was ein Agent zuverlässig wissen muss, wird versioniert im
> Repository abgelegt – als Karte, Entscheidung, Plan und ausführbarer Befehl,
> nicht als Chatprotokoll oder Wissen in einzelnen Köpfen.

## Worum es geht

OpenAI beschreibt im Harness-Engineering-Bericht die Dokumentation im Repository
als „system of record“. Eine kurze `AGENTS.md` wirkt als Inhaltsverzeichnis;
Architektur, Qualitätsstand, aktive und abgeschlossene Pläne sowie technische
Schulden liegen versioniert daneben
([Quelle](../sources/openai-harness.md#kernaussagen)). Der Gedanke ist älter als
KI: Teams brauchen ein dauerhaftes, nachvollziehbares Gedächtnis. Mit Agenten
wird er dringlicher, weil die nächste Sitzung nicht aus dem Gespräch von gestern
lernt. Die Claude-Code-Dokumentation empfiehlt entsprechend, nur das zu notieren,
was nicht ohnehin aus dem Code hervorgeht.

## So setzt man es um

1. **Einstiegskarte knapp halten:** Zweck, Karte der Bereiche, verifizierte
   Installations-, Test- und Buildbefehle, wiederkehrende Fallstricke und Links
   auf tieferes Wissen. Keine öffentliche Dokumentation kopieren.
2. **Entscheidungen mit Begründung:** Architekturentscheidungen (ADRs), Grenzen,
   verworfene Alternativen und Risiken. Ein späterer Agent braucht das *Warum*.
3. **Pläne und Zustand versionieren:** Bei größeren Aufgaben Fortschritt,
   Entscheidungen und offene Punkte im Repo führen; abgeschlossene Pläne als
   Kontext für spätere Änderungen behalten.
4. **Aktualität prüfen:** Dokumente mit Codeänderungen koppeln, Links und
   Befehle maschinell prüfen, regelmäßig veraltete Stellen per kleinem
   Aufräum-PR ersetzen. Geheimnisse und personenbezogene Daten gehören nicht hinein.
5. **Wissen außerhalb des Repos (Praxisvorschlag ohne eigene Quelle):** Bei
   Gesprächen, Mails und Terminen je Entscheidung oder Zusage Herkunft und
   Datum notieren; das Original bleibt im Quellsystem.

## Wo es endet

Dokumentation kann genauso verrotten wie Code; „hohle“ Dokumente sind teurer als
keine. Was der Code bereits eindeutig zeigt, muss nicht wiederholt werden.
Repo-Wissen braucht Ownership und Pflegezeit. Der Harness-Bericht ist ein
Einzelfall mit ungewöhnlich hoher Investition in Werkzeuge und Strukturen
([Claim](../claims/harness-einzelfall.md)); er beweist nicht, dass ein großes
Dokumentationsprogramm in jedem Team wirkt.

## Belege und Verbindungen

- [Claim: OpenAI-Harness-Bericht als Einzelfall](../claims/harness-einzelfall.md)
- [Quelle: OpenAI Harness Engineering](../sources/openai-harness.md) · [Claude Code Best Practices](../sources/claude-code.md) · [GitHub Spec Kit](../sources/spec-kit.md)
- [03 Kontext-Kuratierung](03_kontext-kuratierung.md) · [02 Spec-first](02_spec-first.md) · [06 Architektur-Invarianten](06_architektur-invarianten.md) · [12 Pflege durch Reparatur](12_pflege-durch-reparatur.md) · [17 LLM-Wiki](17_llm-wiki.md)
