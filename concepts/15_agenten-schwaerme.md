---
type: concept
id: agenten-schwaerme
titel: "15 Agenten-Schwärme – Mehr Agenten nur für unabhängige Arbeit"
cluster: arbeitsweise
reife: aufkommend
beleglage: begrenzt
status: aktuell
aktualisiert: 2026-12-22
quellen: [anthropic-multiagent]
---
# 15 Agenten-Schwärme – Mehr Agenten nur für unabhängige Arbeit

> **Kurz gesagt:** Mehrere Agenten sind kein Qualitätsversprechen, sondern eine
> Arbeitsteilungs- und Kostenentscheidung: Sie lohnen sich vor allem, wenn sich
> eine Aufgabe in unabhängige, parallel bearbeitbare Scheiben zerlegen lässt
> und getrennte Kontexte die Arbeit tragen.

## Worum es geht

„Agenten-Schwarm“ ist hier die informelle Bezeichnung für mehrere Agenten, die
arbeitsteilig an einer Aufgabe arbeiten. Anthropic beschreibt das für sein
Research-System als **Orchestrator-Worker-Aufbau**: Ein Lead-Agent zerlegt die
Aufgabe, delegiert an spezialisierte Subagenten mit eigenen Kontextfenstern und
führt die Ergebnisse zusammen ([Claim: Orchestrator-Worker](../claims/orchestrator-worker.md),
[Quelle](../sources/anthropic-multiagent.md#kernaussagen)). Das ist beauftragte
Arbeitsteilung, keine schwarmintelligente Selbstorganisation.

Die Zahl der Agenten ist kein Selbstzweck. In Anthropics Daten verbrauchen
Mehr-Agenten-Systeme rund 15-mal so viele Token wie Chats
([Claim: Tokenkosten](../claims/schwarm-kosten.md)). Gemeinsamer Kontext und
viele Abhängigkeiten gelten als schlecht geeignet; die meisten Coding-Aufgaben
als weniger parallelisierbar als Recherche ([Claim: Grenzen](../claims/schwarm-grenzen.md)).
Getrennte Kontexte entlasten den Lead, brauchen aber kuratierte Aufträge
([03 Kontext-Kuratierung](03_kontext-kuratierung.md)). Entscheidend ist deshalb
nicht „mehr Agenten“, sondern ob unabhängige Scheiben mit klaren Übergaben
existieren.

## So setzt man es um

1. **Entlang unabhängiger Scheiben schneiden.** Jede Scheibe braucht ein eigenes
   Ergebnis und klare Grenzen. Vermeide gemeinsamen Zustand und gemeinsame
   Dateien; wo das nicht geht, gilt ein Schreiber pro Bereich, und
   Nebenläufigkeit braucht Sperren, Ownership oder eine Queue
   ([14 Graph-Orchestrierung](14_graph-orchestrierung.md)). Prüfe vorher, ob
   die Aufgabe überhaupt stärker parallelisierbar ist als eine sequenzielle
   Bearbeitung ([Claim: Grenzen](../claims/schwarm-grenzen.md)).
2. **Den Delegationsauftrag vollständig schreiben.** Ziel, Ergebnisformat,
   erlaubte Werkzeuge und Quellen, Aufgabengrenzen und Abnahmekriterien nennen.
   Ohne detaillierte Beschreibung drohen Doppelarbeit, Lücken oder fehlende
   Information ([Claim: Delegationsauftrag](../claims/delegationsauftrag.md)).
3. **Den Aufwand ausdrücklich skalieren.** Lege Agentenzahl, Werkzeugbudget,
   Tiefe und Abbruchkriterien fest. Anthropic nennt für sein Research-System
   Aufwandsregeln: einfache Faktenfrage mit 1 Agenten und 3-10 Werkzeugaufrufen,
   direkter Vergleich mit 2-4 Subagenten und 10-15 Aufrufen je Subagent,
   komplexe Recherche mit mehr als 10 Subagenten
   ([Claim: Aufwandsregeln](../claims/schwarm-aufwand.md)). Das sind
   systemspezifische Anhaltspunkte, keine Sollwerte für Coding.
4. **Übergaben als Artefakte bauen.** Lass Subagenten ihre Ergebnisse in
   Dateien ablegen und dem Lead nur Pfad und kurze Zusammenfassung geben,
   statt alle Inhalte durch den Lead zu kopieren
   ([Claim: Artefaktübergabe](../claims/artefakt-uebergabe.md)). Ein Ablageort,
   ein Format und eine Version pro Ergebnis; das Repository bleibt das Gedächtnis
   ([04 Repository als Gedächtnis](04_repo-als-gedaechtnis.md)).
5. **Unabhängig prüfen, nicht Agentenzahl zählen.** Tests, Abnahmekriterien und
   ein getrennter Prüfschritt entscheiden, ob ein Beitrag integrierbar ist
   ([08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md),
   [11 Menschliche Verantwortung](11_menschliche-verantwortung.md)). Jeder
   Agent mit Werkzeugzugriff braucht Rechte- und Budgetgrenzen
   ([09 Deterministische Leitplanken](09_deterministische-leitplanken.md),
   [10 Sicherheit als Pflichtprüfung](10_sicherheit-als-pflichtpruefung.md)).
6. **Flaschenhals und Abbruch einplanen.** Anthropics Lead-Agenten warteten
   synchron auf Gruppen von Subagenten; das vereinfacht Koordination, kann
   aber den Informationsfluss blockieren und Steuerung erschweren
   ([Claim: Synchronität](../claims/schwarm-synchronitaet.md)). Lege fest, wer
   steuert, wann ein Lauf abgebrochen wird und was der Lead als fertig
   annimmt.

## Wo es endet

Die Belege sind ein Anbieter-Praxisbericht über ein Rechercheprodukt, keine
unabhängige Studie und keine Messung für Softwareentwicklung
([Quelle](../sources/anthropic-multiagent.md#kernaussagen)). Die berichtete
interne Evaluation – 90,2 % Vorteil für eine konkrete
Multi-Agenten-Konfiguration – ist eine Anbieterangabe ohne veröffentlichte
Methodik und kein allgemeiner Maßstab
([Claim: Interne Evaluation](../claims/schwarm-eval.md)). Viele Aussagen sind
zeitgebunden („today“, „yet“, „currently“).

Mehr Agenten können Doppelarbeit erzeugen, Lücken lassen und die
Koordinationskomplexität erhöhen ([Claim: Grenzen](../claims/schwarm-grenzen.md),
[Claim: Delegationsauftrag](../claims/delegationsauftrag.md)). Bei gemeinsamem
Zustand, dichten Abhängigkeiten oder knappem Budget ist eine kleinere,
sequenzielle Lösung oft die bessere Wahl. Die genannten Subagentenzahlen sind
keine Schwellenwerte; sie beschreiben Anthropics Research-System. Auch ein
Schwarm aus vielen Agenten braucht einen benannten Eigentümer und menschliche
Verantwortung ([11 Menschliche Verantwortung](11_menschliche-verantwortung.md)).

Agenten-Teams und Übergaben behandelt
[19 Agenten-Teams und Übergaben](19_agenten-teams.md).

## Belege und Verbindungen

- [Claim: Orchestrator-Worker](../claims/orchestrator-worker.md) · [Claim: Grenzen](../claims/schwarm-grenzen.md) · [Claim: Tokenkosten](../claims/schwarm-kosten.md)
- [Claim: Delegationsauftrag](../claims/delegationsauftrag.md) · [Claim: Aufwandsregeln](../claims/schwarm-aufwand.md) · [Claim: Artefaktübergabe](../claims/artefakt-uebergabe.md)
- [Claim: Synchronität](../claims/schwarm-synchronitaet.md) · [Claim: Interne Evaluation](../claims/schwarm-eval.md)
- [Quelle: Anthropic – How we built our multi-agent research system](../sources/anthropic-multiagent.md)
- [Interaktiver Beziehungsgraph](../_meta/beziehungen.html) · [Register](../_meta/beziehungen.md)
- Verwandte Konzepte: [19 Agenten-Teams](19_agenten-teams.md) · [03 Kontext-Kuratierung](03_kontext-kuratierung.md) · [04 Repository als Gedächtnis](04_repo-als-gedaechtnis.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [09 Deterministische Leitplanken](09_deterministische-leitplanken.md) · [10 Sicherheit als Pflichtprüfung](10_sicherheit-als-pflichtpruefung.md) · [11 Menschliche Verantwortung](11_menschliche-verantwortung.md) · [14 Graph-Orchestrierung](14_graph-orchestrierung.md)
