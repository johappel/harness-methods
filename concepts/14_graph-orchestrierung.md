---
type: concept
id: graph-orchestrierung
titel: "14 Graph-Orchestrierung – Runtime-Option, nicht Voraussetzung für Zustand und Verzweigung"
cluster: arbeitsweise
reife: aufkommend
beleglage: begrenzt
status: aktuell
aktualisiert: 2026-12-20
quellen: [langgraph-docs]
---
# 14 Graph-Orchestrierung – Runtime-Option, nicht Voraussetzung für Zustand und Verzweigung

> **Kurz gesagt:** Zustand, Schleifen, Verzweigungen, Wiederaufnahme und
> menschliche Freigaben lassen sich zuerst in der Ordnerstruktur und in
> Verträgen darstellen. Eine Graph-Runtime wie LangGraph wird erst dann zur
> sinnvollen Maschinerie, wenn diese Abläufe automatisiert, nebenläufig oder mit
> harten Ausführungsgarantien betrieben werden sollen.

## Worum es geht

LangGraph beschreibt sich als Low-Level-Orchestrierungs-Framework und Runtime für
lang laufende, zustandsbehaftete Agenten. Workflows werden als Graph aus
gemeinsamem Zustand, Knoten und Kanten modelliert; deterministische und
LLM-getriebene Schritte können sich abwechseln; Persistenz, Wiederaufnahme und
Human-in-the-Loop sind eingebaute Primitiven
([Claim](../claims/langgraph-rolle.md),
[Quelle](../sources/langgraph-docs.md#kernaussagen)).

Das zugrunde liegende Konzept ist **explizite Orchestrierung**: Kontrollfluss
und Zustand werden nicht dem Modell überlassen, sondern sichtbar entworfen.
Ob dafür ein Graph-Framework nötig ist, ist eine zweite Frage. Viele
Koordinationsmuster lassen sich bereits mit Dateien, Ordnern und Verträgen
beschreiben. Entscheidend ist nicht, ob ein Ablauf Schleifen oder Verzweigungen
*hat*, sondern ob eine Maschine seinen Zustand, seine Reihenfolge und seine
Wiederaufnahme unter Fehlern und Gleichzeitigkeit *erzwingen* muss.

## Was die Ordnerstruktur organisiert

| Muster | Dateibasiert in [ICM](16_interpretable-context-methodology.md) | Wo die Dateilösung endet |
|---|---|---|
| Expliziter Zustand, zunächst ungeprüft | Frontmatter wie `status: offen` und ein `check.md` mit `fail: …`; der nächste Schritt liest nur den Dateizustand. | Ein Agent kann einen falschen Status schreiben; es gibt keine Transaktion und keine Rechteprüfung. |
| Schleife: alle Quellen nach Änderungen durchsuchen | Vertrag plus Skript: Quellenmanifest, Hashes oder Zeitstempel, `seen`-Datei; jeder Lauf verarbeitet nur neue oder geänderte Quellen. | Unbegrenzte Hintergrundschleifen, zeitgesteuerte Läufe und viele parallele Worker brauchen Scheduler und Sperren. |
| Verzweigung: verschiedene Publikationsformate | Je Format ein eigener Ordner, Vertrag und eine Vorlage; die Auswahlregel steht explizit im Plan oder Vertrag. | Viele dynamische Regeln und ereignisgesteuerte Weiterleitungen werden schnell zu Code; ein kleines Skript ist dann verlässlicher als Agentenwillkür. |
| Wiederaufnahme nach Fehlern | Fortschritts- und Entscheidungsprotokoll, offene Aufgaben und ein belastbarer Checkpoint in einer Datei; Schritte idempotent bauen; ein neuer Agent liest dort weiter. | Absturz mitten im Schreibvorgang, doppelte Seiteneffekte oder verteilte Worker brauchen echte Persistenz- und Retry-Garantien. |
| Menschliche Unterbrechung | `status: wartet_auf_freigabe` plus Freigabevermerk mit Entscheidung, Datum und Person; bis dahin wird nichts veröffentlicht. | Ohne Werkzeug- und Rechteprüfung kann ein Agent den Marker ignorieren oder ändern; belastbare Audit-Anforderungen brauchen Zugriffskontrolle. |
| Übergabe und Nebenläufigkeit | Genehmigter Output wird in einen eigenen Publikationsordner mit Übergabevertrag übergeben; ein Schreiber pro Ordner. Zwei Formate dürfen in getrennte Ordner parallel schreiben. | Gleichzeitige Schreiber auf gemeinsamem Zustand brauchen Locks, Ownership, Queue oder Datenbank. Eine Übergabe nach Genehmigung ist noch keine Nebenläufigkeit. |

Das ist der Kern der Kritik: „Schleife“, „Verzweigung“ und „Freigabe“ sind
zuerst **Modellierungsmuster**, keine Runtime-Merkmale. Eine Ordnerstruktur kann
sie für sequenzielle, menschlich getaktete und überprüfbare Arbeit vollständig
tragfähig abbilden – besonders dann, wenn keine zwei Akteure gleichzeitig
denselben Zustand verändern.

## Wann eine Graph-Runtime sinnvoll wird

Die Runtime wird interessant, wenn nicht nur der Ablauf, sondern seine
**Ausführung** garantiert werden muss: geplanter Start ohne anwesende Person,
Fortsetzung nach Prozessende, Sperren und Konfliktauflösung bei parallelen
Schreibern, ereignisbasierte Übergänge, Wiederholung mit kontrollierten
Seiteneffekten oder viele gleichzeitige Sitzungen und Nutzer. Dann sind die
Persistenz- und Wiederaufnahme-Primitiven von LangGraph nützlich – als
Implementierungsoption neben Queues, CI, Datenbanken oder Workflow-Engines,
nicht als einzige Antwort.

## So entscheidet man

1. **Zuerst als Dateien modellieren:** Status, Übergaben, Prüfungen, Fortschritt
   und Freigaben. Kann ein neuer Agent nach wenigen Lesevorgängen
   weiterarbeiten? Dann ist die Struktur tragfähig.
2. **Wiederholbares mit Skripten lösen:** Quellen-Diff, Hash-Listen,
   Formatwahl und Idempotenz sind deterministische Schritte; sie brauchen
   keinen Agentenknoten und keinen Graphen.
3. **Runtime erst bei Ausführungsgarantien ergänzen:** Gleichzeitigkeit,
   automatische Trigger, Wiederaufnahme über Prozessgrenzen oder hohe
   Zuverlässigkeitsansprüche. Dann explizit entscheiden, ob LangGraph oder ein
   einfacheres Mittel die kleinste ausreichende Maschinerie ist.
4. **Fachliche Konzepte gelten weiter:** kleine Scheiben, ausführbare
   Prüfungen, Sicherheit, Leitplanken und menschliche Verantwortung werden durch
   eine Runtime nicht ersetzt.

## Wo es endet

Die LangGraph-Dokumentation ist Anbieterdokumentation; eine unabhängige Studie
zu Komplexitäts- oder Produktivitätsvorteilen wurde hier nicht ausgewertet.
Eine Ordnerstruktur ist ein Koordinationsmedium, keine Ausführungsmaschine: Sie
garantiert weder Atomarität noch Sperren noch Rechte. Umgekehrt ersetzt eine
Graph-Runtime keine Produktabsicht, keine Kontextauswahl und keine
Verifikation. Die Wahl ist eine Architekturentscheidung: so viel Struktur wie
nötig, so wenig Maschinerie wie möglich.

## Belege und Verbindungen

- [Claim: LangGraph ist Runtime, nicht Methode](../claims/langgraph-rolle.md)
- [Quelle: LangGraph overview](../sources/langgraph-docs.md)
- [Interaktiver Beziehungsgraph](../_meta/beziehungen.html) · [Register](../_meta/beziehungen.md)
- [04 Repository als Gedächtnis](04_repo-als-gedaechtnis.md) · [05 Kleine Batches](05_kleine-batches.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [09 Deterministische Leitplanken](09_deterministische-leitplanken.md) · [11 Menschliche Verantwortung](11_menschliche-verantwortung.md) · [15 Agenten-Schwärme](15_agenten-schwaerme.md) · [16 Interpretable Context Methodology](16_interpretable-context-methodology.md)
