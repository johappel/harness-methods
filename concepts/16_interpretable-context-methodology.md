---
type: concept
id: interpretable-context-methodology
titel: "16 Interpretable Context Methodology (ICM) – Ordnerstruktur als Orchestrierung"
cluster: arbeitsweise
reife: aufkommend
beleglage: begrenzt
status: aktuell
aktualisiert: 2026-12-22
quellen: [icm-paper]
---
# 16 Interpretable Context Methodology (ICM) – Ordnerstruktur als Orchestrierung

> **Kurz gesagt:** ICM orchestriert mehrstufige Agentenarbeit durch
> Dateisystemstruktur statt durch Framework-Code: nummerierte Ordner markieren
> Stufen, Markdown-Dateien tragen Prompts und Kontext, lokale Skripte erledigen
> mechanische Arbeit. Das passt vor allem für sequenzielle, wiederholbare
> Abläufe, an denen ein Mensch die Zwischenstände prüft.

## Worum es geht

Interpretable Context Methodology (ICM) ist die Arbeitsweise, nach der dieses
Wissens-Bundle aufgebaut ist: kleine Wegweiser, getrennte Regale, prüfbare
Notizen, ein Gedanke pro Konzept. Van Clief und McDermott beschreiben sie als
Methode, die Framework-Orchestrierung durch Dateisystemstruktur ersetzt:
Nummerierte Ordner repräsentieren Stufen, Markdown-Dateien tragen Prompts und
Kontext für einen orchestrierenden Agenten, lokale Skripte erledigen
mechanische Arbeit ([Claim: ICM-Methode](../claims/icm-methode.md),
[Quelle](../sources/icm-paper.md#kernaussagen)). Auch wenn der Agent
Subaufgaben delegiert, beziehen diese ihren Kontext aus derselben
Ordnerstruktur. Die Koordination liegt in der Ordnerstruktur und nicht in
einem Framework aus Nachrichten und Zustandsobjekten.

Der Kontext ist in fünf Schichten gegliedert
([Claim: Stufenvertrag](../claims/icm-stufenvertrag.md)): Identität,
Aufgaben-Routing, Stufenvertrag, stabiles Referenzmaterial und die
Arbeitsartefakte des konkreten Laufs. Jeder Stufenvertrag benennt über eine
Inputs-Tabelle genau, welche Dateien und Abschnitte die Stufe lesen soll. Der
Output einer Stufe ist der Input der nächsten; der Mensch kann ihn vor dem
Weiterlauf lesen und ändern. ICM ist damit eine Methode für die Arbeitsteilung
zwischen einem Agenten, dem Dateisystem und prüfenden Menschen – kein Framework
und keine Runtime.

## So setzt man es um

1. **Einstieg und Landkarte klein halten.** Der Einstieg sagt, wo man ist und
   wohin man für welche Aufgabe geht; die Landkarte ordnet Regale und Stufen.
   Im Paper heißen die zentralen Dateien `CLAUDE.md` und `CONTEXT.md`; dieses
   Bundle nutzt [AGENTS.md](../AGENTS.md) als Einstieg und
   [CONTEXT.md](../CONTEXT.md) als Landkarte.
2. **Jede Stufe als Ordner mit genau einem Job und eigenem Vertrag anlegen.**
   Der Stufenvertrag nennt Inputs, Prozess, Outputs und Prüfung; die Nummerierung
   codiert die Reihenfolge. Der Output-Ordner wird zum Übergabepunkt
   ([Claim: Stufenvertrag](../claims/icm-stufenvertrag.md)).
3. **Kontext pro Stufe zuschneiden.** Lade nur die im Stufenvertrag genannten
   Dateien und Abschnitte. Trenne stabiles Referenzmaterial (Regeln, Vorlagen,
   Konventionen) von den Arbeitsartefakten des einzelnen Laufs
   ([Claim: Stufenvertrag](../claims/icm-stufenvertrag.md)); das ist die
   konkrete Form von [03 Kontext-Kuratierung](03_kontext-kuratierung.md).
4. **Zwischenstände als bearbeitbare Dateien führen.** Markdown und JSON sind
   das Übergabeformat; jeder Output ist eine Fläche zum Lesen, Ändern und
   erneuten Prüfen, bevor die nächste Stufe startet
   ([Claim: Stufenvertrag](../claims/icm-stufenvertrag.md)). Die
   Verantwortung für Inhalt und Freigabe bleibt beim Menschen
   ([11 Menschliche Verantwortung](11_menschliche-verantwortung.md)).
5. **Mechanische Schritte an lokale Skripte geben.** Abrufen, Verschieben,
   Formatieren und andere Arbeit, die kein Modellurteil braucht, gehört in
   Skripte ([Claim: ICM-Methode](../claims/icm-methode.md)). Was davon
   verbindlich gelten soll, prüfen ausführbare Prüfungen und mechanische
   Leitplanken ([08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md),
   [09 Deterministische Leitplanken](09_deterministische-leitplanken.md)).
6. **Fabrik und Produkt trennen.** Regeln, Vorlagen und Konventionen werden
   einmal konfiguriert; jeder Lauf erzeugt damit neue Arbeitsartefakte in den
   vorgesehenen Ordnern. Das macht den Ablauf wiederholbar und das Repository
   zum Gedächtnis ([04 Repository als Gedächtnis](04_repo-als-gedaechtnis.md)).
7. **Anwendungsgrenzen prüfen.** Wenn Echtzeit-Kollaboration mehrerer Agenten,
   hohe Nebenläufigkeit oder automatische Verzweigungen im Spiel sind, ist ICM
   laut seinen Autoren nicht die richtige Maschinerie
   ([Claim: Grenzen](../claims/icm-grenzen.md)); dann kommt eine Runtime ins
   Spiel ([14 Graph-Orchestrierung](14_graph-orchestrierung.md)).

## Wo es endet

Die Autoren grenzen ICM auf sequenzielle, wiederholbare, menschlich geprüfte
Workflows ein. Echtzeit-Mehr-Agenten-Kollaboration, hohe Nebenläufigkeit mit
vielen gleichzeitigen Nutzern und komplexe automatische Verzweigungen sind
laut ihnen nicht sein Anwendungsbereich; dafür braucht es
Nachrichteninfrastruktur, Queues und Zustandsisolierung
([Claim: Grenzen](../claims/icm-grenzen.md)).

Die Beleglage ist begrenzt. Die Autoren berichten selbstberichtete
Praktikererfahrungen aus einer selbstgewählten, invite-only-Community und
Tests mit einer einzigen Modellfamilie; die Mehrheit der Nutzung liegt in der
Content-Produktion. Eine kontrollierte Vergleichsstudie zwischen geschichtetem
Kontext und einem monolithischen Prompt-Ansatz liegt nicht vor
([Claim: Evidenz](../claims/icm-evidenz.md)). Ob ICM messbar bessere
Ergebnisse liefert, ist damit offen.

Dateien machen Zwischenstände sichtbar und bearbeitbar, nicht automatisch
richtig. Qualität, Sicherheit und Rechte bleiben Aufgabe eigener Konzepte und
Prüfungen; die Ordnerstruktur allein garantiert weder Atomarität noch Sperren
noch korrekte Ergebnisse ([08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md),
[09 Deterministische Leitplanken](09_deterministische-leitplanken.md),
[10 Sicherheit als Pflichtprüfung](10_sicherheit-als-pflichtpruefung.md)).
Ordner erzwingen auch keine Rechte an angebundenen Systemen; das regelt
[22 Konnektoren und Rechte](22_konnektoren-und-rechte.md).
Auch die menschliche Prüfung lässt sich durch eine Datei nicht ersetzen
([11 Menschliche Verantwortung](11_menschliche-verantwortung.md)).

## Belege und Verbindungen

- [Claim: ICM-Methode](../claims/icm-methode.md) · [Claim: Stufenvertrag](../claims/icm-stufenvertrag.md) · [Claim: Grenzen](../claims/icm-grenzen.md) · [Claim: Evidenz](../claims/icm-evidenz.md)
- [Quelle: Interpretable Context Methodology: Folder Structure as Agent Architecture](../sources/icm-paper.md)
- [Interaktiver Beziehungsgraph](../_meta/beziehungen.html) · [Register](../_meta/beziehungen.md)
- Verwandte Konzepte: [03 Kontext-Kuratierung](03_kontext-kuratierung.md) · [04 Repository als Gedächtnis](04_repo-als-gedaechtnis.md) · [05 Kleine Batches](05_kleine-batches.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [09 Deterministische Leitplanken](09_deterministische-leitplanken.md) · [10 Sicherheit als Pflichtprüfung](10_sicherheit-als-pflichtpruefung.md) · [11 Menschliche Verantwortung](11_menschliche-verantwortung.md) · [14 Graph-Orchestrierung](14_graph-orchestrierung.md) · [15 Agenten-Schwärme](15_agenten-schwaerme.md) · [17 LLM-Wiki](17_llm-wiki.md) · [18 Skills-as-Folders](18_skills-as-folders.md)
