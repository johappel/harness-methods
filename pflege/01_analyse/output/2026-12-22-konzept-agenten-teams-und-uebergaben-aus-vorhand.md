---
type: pflege-analyse
id: 2026-12-22-konzept-agenten-teams-und-uebergaben-aus-vorhand
status: vorschlag
analysiert: 2026-12-22
auftrag: "../../anfragen/2026-12-22-konzept-agenten-teams-und-uebergaben-aus-vorhand.md"
---
# Pflegeanalyse: Konzept Agenten-Teams und Übergaben

## 1. Einordnung

Neues Konzept aus vorhandenen Belegen. Eigenständige Idee gegenüber Konzept 15
(ob mehrere Agenten lohnen) und 14 (Runtime): wie Steuerung und Kontext zwischen
Agenten verteilt werden. Beleglage `begrenzt`.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Die vier Quellennotizen verweisen schon auf 14 und 15. Das Konzept verlinkt auf
15, 14 und 03; von 15 und `CONTEXT.md` führt je ein Link dorthin.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

`agenten-schwaerme` baut auf Kontext-Kuratierung und Prüfungen; Sicherheit,
Leitplanken und Verantwortung werden darin bedacht. Die neuen Zeilen stehen in
Abschnitt 5. Für 14 wird keine typisierte Beziehung vorgeschlagen.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `concepts/19_agenten-teams.md` | neu | Wortlaut im Entwurf unten. |
| `concepts/15_agenten-schwaerme.md` | ändern | In „Wo es endet“ ein Satz mit Link: Teams und Übergaben behandelt Konzept 19. Link auch unter „Verwandte Konzepte“; `aktualisiert` setzen. |
| `_meta/beziehungen.md` | ändern | Vier Zeilen aus Abschnitt 5. |
| `_tools/index.py` | ändern | Beschriftung und Position für `agenten-teams` im Sinngraphen. |
| `CONTEXT.md` | ändern | In Route „Team einführen“ nach Konzept 15 auf 19 verlinken. |
| `_meta/graph.jsonl` | ändern | Neu erzeugt. |
| `_meta/viz.html` | ändern | Neu erzeugt. |
| `_meta/beziehungen.html` | ändern | Neu erzeugt. |
| `_meta/beziehungen.svg` | ändern | Neu erzeugt. |
| `log.md` | ändern | Eintrag anhängen. |

### Entwurf Konzept 19

Im Entwurf steht zwischen `]` und `(` ein Leerzeichen, damit die Linkprüfung die
noch nicht angelegte Notiz nicht meldet. Beim Anwenden wird es entfernt.

    ---
    type: concept
    id: agenten-teams
    titel: "19 Agenten-Teams und Übergaben – Festlegen, wer steuert und was mitwandert"
    cluster: arbeitsweise
    reife: aufkommend
    beleglage: begrenzt
    status: aktuell
    aktualisiert: 2026-12-22
    quellen: [claude-code-agent-teams, openai-agents-handoffs, mast-fehlertaxonomie, mseval-coordination-mode]
    ---
    # 19 Agenten-Teams und Übergaben – Festlegen, wer steuert und was mitwandert
    
    > **Kurz gesagt:** Wenn mehrere Agenten zusammenarbeiten, ist die Koordinationsform
    > eine eigene Entwurfsentscheidung: Wer steuert, und welcher Kontext wandert mit?
    
    ## Worum es geht
    
    Beim Orchestrator-Worker-Aufbau ([15 Agenten-Schwärme] (15_agenten-schwaerme.md))
    berichten Subagenten an einen Lead. In Agent Teams können sich Teammates dagegen
    Aufgaben aus einer gemeinsamen Liste nehmen und einander schreiben
    ([Quelle] (../sources/claude-code-agent-teams.md#kernaussagen)). Bei einem Handoff
    übernimmt ein anderer Agent, im OpenAI Agents SDK standardmäßig mit der bisherigen
    Historie ([Claim: Handoff] (../claims/handoff-verlauf.md)).
    
    ## So setzt man es um
    
    1. **Die einfachste Form wählen.** Ein Team nur, wenn Teammates Befunde teilen und
       einander widersprechen sollen; für fokussierte Arbeit mit Rückmeldung reichen
       Subagenten ([Quelle] (../sources/claude-code-agent-teams.md#kernaussagen)).
    2. **Steuerung benennen.** Festlegen, wer Aufgaben vergibt, wer abschließt und wer
       abbricht.
    3. **Den übergebenen Kontext festlegen.** Entscheiden, was mitwandert und was
       gefiltert wird.
    4. **Koordination prüfen wie Code.** Die Form an eigenen Aufgaben vergleichen;
       Fehler auch im Zusammenspiel suchen, nicht nur beim Modell
       ([Claim: Systemdesign] (../claims/mast-systemdesign.md)).
    
    ## Wo es endet
    
    Die Belege sind zwei Anbieterdokumentationen und zwei Preprints. Sie zeigen nicht,
    dass Teams oder Handoffs bessere Ergebnisse liefern. Agent Teams sind laut Anbieter
    experimentell ([Claim: Status] (../claims/claude-code-teams-experimentell.md)) und
    verbrauchen deutlich mehr Tokens ([Claim: Aufwand] (../claims/claude-code-teams-aufwand.md)).
    Dass die Topologie Ergebnisse stark verschieben kann, stammt aus einem kleinen
    Benchmark ([Claim: Streuung] (../claims/mseval-topologie-streuung.md)). Die Schritte
    2 bis 4 sind redaktionelle Empfehlungen.
    
    ## Belege und Verbindungen
    
    - [Claim: Handoff] (../claims/handoff-verlauf.md) · [Claim: Status] (../claims/claude-code-teams-experimentell.md) · [Claim: Aufwand] (../claims/claude-code-teams-aufwand.md)
    - [Claim: Fehlermodi] (../claims/mast-fehlermodi.md) · [Claim: Systemdesign] (../claims/mast-systemdesign.md) · [Claim: Streuung] (../claims/mseval-topologie-streuung.md)
    - [Quelle: Claude Code Agent Teams] (../sources/claude-code-agent-teams.md) · [Quelle: OpenAI Handoffs] (../sources/openai-agents-handoffs.md)
    - [Quelle: MAST] (../sources/mast-fehlertaxonomie.md) · [Quelle: MSEval] (../sources/mseval-coordination-mode.md)
    - Verwandte Konzepte: [15 Agenten-Schwärme] (15_agenten-schwaerme.md) · [14 Graph-Orchestrierung] (14_graph-orchestrierung.md) · [03 Kontext-Kuratierung] (03_kontext-kuratierung.md)

## 5. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `agenten-teams` | baut_auf | `agenten-schwaerme` | Ob mehr als ein Agent nötig ist, wird zuerst entschieden; dann die Koordinationsform. |
| `agenten-teams` | baut_auf | `kontext-kuratierung` | Jede Übergabe entscheidet, welcher Kontext mitwandert. |
| `menschliche-verantwortung` | bedacht_in | `agenten-teams` | Wechselnde oder verteilte Steuerung braucht einen benannten Eigentümer. |
| `deterministische-leitplanken` | bedacht_in | `agenten-teams` | Selbst zugewiesene Aufgaben brauchen mechanische Grenzen für Dateien, Werkzeuge und Budgets. |

## 6. Nicht ändern / offen

- Keine neuen Quellen oder Claims; die Belege werden in diesem Lauf nicht erneut
  gegen die Volltexte geprüft (Prüfdatum der Claims: 2026-12-21).
- Die MAST-Zählungen je Kategorie werden nicht verwendet.
- Die AGENTS-Regel zum Vorlegen von Freigaben ist nicht Teil dieses Falls.

## 7. Aufwand und Risiko

Eine neue Notiz und kleine Ergänzungen. Hauptrisiko: Die Schritte 2 bis 4 gehen
über die Belege hinaus; der Entwurf kennzeichnet sie als redaktionell.

## Übergabe

Der Entscheidungsstand steht im Entscheidungsblatt
`../../entscheidungen/2026-12-22-konzept-agenten-teams-und-uebergaben-aus-vorhand.md`.
