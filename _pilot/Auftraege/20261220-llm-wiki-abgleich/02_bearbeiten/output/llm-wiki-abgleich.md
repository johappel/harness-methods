# LLM-Wiki – belegter Abgleich mit harness-methods

**Auftrag:** `20261220-llm-wiki-abgleich` · **Stand:** 2026-12-20

**Lesehinweis:** Mit „LLM-Wiki“ ist hier ausschließlich das Idea File von Andrej Karpathy gemeint (Q1/Q2, abgerufen am 20.12.2026). Als **belegt** gekennzeichnete Aussagen stammen aus dem Eingang oder den genannten Quellen. Als **Einordnung (Annahme)** gekennzeichnete Sätze sind Analyse und Vorschlag des bearbeitenden Agenten, keine Aussagen der Primärquelle. Mit **offen** gekennzeichnete Punkte sind ungeklärt.

## Kurzfazit

LLM-Wiki ist ein 2026 veröffentlichtes Ideenpapier für eine dauerhaft vom LLM gepflegte, verlinkte Markdown-Wissensbasis. Es teilt mit dem Bundle die Orientierung an versionierten, navigierbaren Dateien und wiederkehrender Pflege. Es geht über dessen allgemeine Vorstellung eines Repository-Gedächtnisses hinaus, indem es das schrittweise Verdichten von Quellen zu einem Wiki und das Zurückschreiben von Antworten ausdrücklich zum Kern macht. Es bleibt hinter dem Bundle zurück, wo unabhängige ausführbare Prüfungen und klare menschliche Verantwortung gefordert sind. Einen direkten logischen Widerspruch sehe ich nicht; die Spannungen betreffen den Geltungsbereich, den Wartungsaufwand und die Zuständigkeit für das Geschriebene (Einordnung/Annahme).

## 1. Was ist LLM-Wiki? (belegt)

- **Art und Herkunft:** Der GitHub-Gist `karpathy/llm-wiki` mit der Datei `llm-wiki.md` wurde laut Gist-Seite am 4. April 2026 angelegt (Q1). Die Datei heißt „LLM Wiki – A pattern for building personal knowledge bases using LLMs“. Sie bezeichnet sich selbst als „idea file“, das an einen LLM-Agenten weitergegeben und mit dessen Hilfe an die eigenen Bedürfnisse angepasst werden soll; Verzeichnisstruktur, Schema, Seitenformate und Werkzeuge bleiben ausdrücklich offen (Q2, § Note).
- **Kernidee:** Statt bei jeder Frage nur relevante Rohstücke abzurufen (RAG), baut und pflegt das LLM schrittweise ein persistentes, untereinander verlinktes Markdown-Wiki zwischen Nutzer und Rohquellen. Bei einer neuen Quelle wird sie nicht nur indexiert, sondern gelesen, ausgewertet und in bestehende Entitäts- und Themenseiten integriert; Widersprüche werden vermerkt und Synthesen angepasst. Das Wissen wird einmal verdichtet und anschließend aktuell gehalten (Q2, § The core idea).
- **Drei Schichten:** (1) **Raw sources** sind die kuratierte Quellsammlung und unveränderlich; das LLM liest sie, ändert sie aber nie. (2) **Wiki** ist ein Verzeichnis LLM-generierter Markdown-Dateien für Zusammenfassungen, Entitäten, Konzepte, Vergleiche, Übersicht und Synthese; das LLM schreibt und pflegt es, der Mensch liest. (3) **Schema** ist ein Dokument wie `CLAUDE.md` oder `AGENTS.md`, das Struktur, Konventionen und Abläufe vorgibt und von Mensch und LLM gemeinsam weiterentwickelt wird (Q2, § Architecture).
- **Abläufe:** **Ingest** liest eine neue Quelle, schreibt eine Zusammenfassung, aktualisiert Index sowie betroffene Seiten und ergänzt das Log. **Query** sucht und liest relevante Wiki-Seiten und antwortet mit Belegen; gute Antworten können als neue Seiten ins Wiki zurückfließen. **Lint** lässt das LLM das Wiki regelmäßig auf Widersprüche, veraltete Aussagen, verwaiste Seiten, fehlende Konzeptseiten oder Querverweise sowie Datenlücken prüfen (Q2, § Operations).
- **Navigation:** `index.md` ist ein inhaltlicher Katalog aller Seiten mit Links und Kurzbeschreibungen; `log.md` ist ein chronologisches, append-only geführtes Protokoll. Die Primärquelle berichtet aus der Erfahrung des Autors, dass Index-first auch bei mittlerer Größe (etwa 100 Quellen, hunderte Seiten) ohne Embedding-RAG gut funktioniert und ein lokales Suchwerkzeug optional hinzukommen kann. Das Wiki wird ferner als Git-Repository aus Markdown geführt (Q2, §§ Indexing and logging, Optional: CLI tools, Tips and tricks).
- **Charakter der Belege:** Die Primärquelle ist ein knappes konzeptionelles Idea File. Sie begründet den Nutzen argumentativ („Why this works“) und nennt persönliche Erfahrungen, stellt aber keine kontrollierte Messung oder unabhängige Evaluation von Korrektheit, Wartungseinsparung oder Skalierbarkeit vor (Q1/Q2, insbesondere § Note).

## 2. Abgleich mit den fünf genannten Konzepten

### 2.1 ICM – Ordnerstruktur als Orchestrierung

**LLM-Wiki (belegt):** Das Schema kann wie `AGENTS.md` oder `CLAUDE.md` heißen und hält fest, wie das Wiki strukturiert ist und welche Arbeitsabläufe beim Aufnehmen, Abfragen und Pflegen gelten. Lokale Werkzeuge werden optional für die Suche genannt; ein nummeriertes Stufenmodell mit Stufenverträgen definiert die Primärquelle nicht (Q2, §§ Architecture, Optional: CLI tools, Note).

**Bundle (belegt):** ICM orchestriert mehrstufige Agentenarbeit durch nummerierte Ordner, einen Job je Stufe und einen Stufenvertrag mit Inputs, Prozess, Outputs und Prüfung. Der Output einer Stufe ist der Input der nächsten; der Mensch kann Zwischenstände lesen und ändern, mechanische Arbeit liegt bei lokalen Skripten. Die Methode ist auf sequenzielle, wiederholbare, menschlich geprüfte Abläufe begrenzt (`concepts/16_interpretable-context-methodology.md`, §§ Kurz gesagt, Worum es geht, So setzt man es um, Wo es endet).

**Einordnung (Annahme):** Die Deckung liegt im Dateimodell: Markdown, Dateisystem als Schnittstelle, Agenteninstruktionen und optionale lokale Werkzeuge. LLM-Wiki ergänzt einen persistenten Wissensspeicher, ICM liefert die Ordnung für wiederholbare Arbeitsgänge; man könnte Ingest, Query und Lint in Stufenverträge fassen, muss es aber nicht. Die Spannung betrifft die Kontrolle: LLM-Wiki lässt das LLM die Wiki-Schicht „entirely“ besitzen, während ICM menschliche Einsicht und Änderung an Zwischenständen vorsieht. Das ist kein begrifflicher Widerspruch – Schreibzuständigkeit für Wiki-Seiten ist nicht dasselbe wie Kontrolle des gesamten Arbeitsablaufs –, kann aber unterschiedliche Standard-Autonomie erzeugen, wenn das Schema keine Prüfpunkte vorsieht.

### 2.2 Kontext-Kuratierung – Wenige starke Signale

**LLM-Wiki (belegt):** Der Ansatz stellt vorverdichtete Wiki-Seiten und einen inhaltsorientierten Index vor die Rohquellen. Bei einer Frage liest das LLM zuerst den Index und dann die passenden Seiten; bei neuen Quellen werden bestehende Seiten aktualisiert und Widersprüche vermerkt. Der Autor nennt den Ansatz ausdrücklich für mittlere Größenordnungen geeignet (Q2, §§ The core idea, Operations, Indexing and logging).

**Bundle (belegt):** Kontext ist eine endliche Aufmerksamkeitsressource. Gute Kuratierung heißt, die kleinste vollständige Menge hochsignaler Informationen zu wählen, aktuell und aufgabenbezogen zu halten und über verlässliche Verweise gerade rechtzeitig nachzuladen. Kleine Kontexte sind kein Selbstzweck: Zu wenig führt zu Annahmen und erfundenen Schnittstellen; die Belege sind überwiegend Praxis- und Anbieterliteratur und ersetzen keine Messung auf der eigenen Aufgabe (`concepts/03_kontext-kuratierung.md`, §§ Worum es geht, So setzt man es um, Wo es endet).

**Einordnung (Annahme):** Beide wollen eine kuratierte, navigierbare Wissensfläche statt eines möglichst großen Textstapels; Index-first und Querverweise sind eine Form von Kontext-Kuratierung. LLM-Wiki geht durch die wiederverwendbare, vorverdichtete Zwischenschicht darüber hinaus: Nicht nur auswählen, sondern Wissen einmal synthetisieren und fortschreiben. Die Spannung liegt im Vertrauen auf diese Ableitung. Zusammenfassungen können Nuancen verlieren oder veralten; das Wiki begegnet dem mit Lint, also erneut LLM-basierter Prüfung. Ob das bei wachsendem Bestand zuverlässig und günstiger ist, belegt die Primärquelle nicht. Für belastbare Einzelaussagen bleibt die unveränderliche Rohquelle die maßgebliche Grundlage; der Kuratierungsgewinn ist eine plausible, aber lokal zu prüfende Annahme.

### 2.3 Repository als Gedächtnis – Wissen versionieren

**LLM-Wiki (belegt):** Das Wiki besteht aus Markdown-Dateien und wird als Git-Repository geführt, was Versionshistorie, Branches und Zusammenarbeit ermöglicht. `index.md`, `log.md`, Querverweise und die Möglichkeit, Antworten als neue Seiten abzulegen, machen Akkumulation und Nachvollziehbarkeit explizit. Bei neuen Quellen werden auch Widersprüche zu älteren Aussagen festgehalten (Q2, §§ The core idea, Operations, Indexing and logging, Tips and tricks).

**Bundle (belegt):** Das Repository ist das „system of record“: Einstiegskarte, Entscheidungen mit Begründung, Pläne, Zustand und verifizierte Befehle liegen versioniert im Repo statt in Chatprotokollen oder Köpfen. Dokumentation kann verrotten; „hohle“ Dokumente sind teurer als keine. Repo-Wissen braucht Ownership, Pflegezeit und regelmäßige Aktualitätsprüfung (`concepts/04_repo-als-gedaechtnis.md`, §§ Worum es geht, So setzt man es um, Wo es endet). Die Spielregel des Bundles lautet außerdem „Links statt Kopien; ein Fakt hat einen Ort“ (`AGENTS.md`, § Spielregeln).

**Einordnung (Annahme):** Hier liegt die stärkste Deckung: Beide behandeln versionierte, verlinkte, dauerhafte Dateien als externe Erinnerung jenseits des einzelnen Chats. LLM-Wiki konkretisiert die laufende Verdichtung und Mehrseiten-Pflege, während das Bundle breiter auch Code, Architekturentscheidungen, Pläne und Arbeitszustand umfasst. Eine Spannung besteht zwischen der Erwartung des Autors, der Wartungsaufwand tendiere gegen null, weil das LLM sich nicht langweile, und der Bundle-Warnung vor verrottender Dokumentation, Ownership-Last und hohlen Seiten. Das ist ein ungeklärter Erfahrungskonflikt, kein logischer Widerspruch. Zudem erzeugt ein zusammenfassendes Wiki notwendigerweise abgeleitete Wiederholungen; ohne klare Quellenbindung je Aussage kann es die Bundle-Regel „ein Fakt hat einen Ort“ verletzen. Die Primärquelle macht die Rohquellen zur Wahrheit und verlangt Belege für Antworten, regelt die Provenienz einzelner Wiki-Aussagen aber nicht ausdrücklich.

### 2.4 Ausführbare Prüfungen – Fertig heißt bestanden

**LLM-Wiki (belegt):** Lint ist eine regelmäßige, vom LLM durchgeführte Gesundheitsprüfung des Wikis: Widersprüche zwischen Seiten, veraltete Aussagen, verwaiste Seiten, fehlende Konzeptseiten, fehlende Querverweise und Datenlücken. Die Bestandteile von `index.md` und `log.md` sind so beschrieben, dass einfache Werkzeuge das Log auslesen können; Suchwerkzeuge sind optional. Ein ausführbares Abnahmekriterium mit Bestehen/Fehlschlagen oder automatisierte Schema-/Linkprüfungen werden nicht festgelegt (Q2, §§ Operations, Indexing and logging, Optional: CLI tools).

**Bundle (belegt):** „Fertig“ verlangt ein unabhängiges Signal – Test, Build, Linter oder Laufzeitprüfung – mit Bestehen/Fehlschlagen und konkreten Abnahmekriterien. Tests können aber falsch, unvollständig oder selbst KI-generiert sein; grüne Tests beweisen weder Sicherheit noch Nutzerwert noch Wartbarkeit. Ein Agent soll Prüfungen nicht weichspülen (`concepts/08_ausfuehrbare-pruefungen.md`, §§ Kurz gesagt, So setzt man es um, Wo es endet).

**Einordnung (Annahme):** Beide kennen wiederkehrende, strukturierte Prüfung; LLM-basiertes Lint kann semantische Wiki-Mängel finden, die klassische Tests nicht abdecken, und geht insofern über ein reines Testregime hinaus. Als Ersatz für ausführbare Prüfungen taugt es nicht: Lint ist eine Modellbeurteilung, kein unabhängiges reproduzierbares Signal. Die Primärquelle widerspricht dem Bundle nicht direkt, bleibt aber an dieser Stelle zurück. Deterministische Link-, Schema- und Quellenprüfungen wären eine mögliche Ergänzung beim Ausbau; sie stehen nicht im Idea File und dürfen nicht mit `check.md` oder einem automatischen Gate verwechselt werden.

### 2.5 Menschliche Verantwortung – Prüfen, entscheiden, lernen

**LLM-Wiki (belegt):** Der Mensch wählt Quellen aus, lenkt die Analyse, stellt Fragen und denkt über die Bedeutung des Materials nach; das LLM erledigt Zusammenfassen, Querverweisen, Einsortieren und Buchführung und schreibt das Wiki. Der Autor bevorzugt persönlich, Quellen einzeln aufzunehmen, sich beteiligt zu halten, Zusammenfassungen zu lesen und Hinweise zur Gewichtung zu geben; für Teams nennt er menschliche Beteiligung an Prüfungen als Möglichkeit („possibly“). Lint schlägt Prüfungen vor, die das LLM ausführt (Q2, §§ The core idea, Operations, Why this works).

**Bundle (belegt):** Verantwortung trägt das Team, nicht der Agent: Es setzt Ziele, prüft Ergebnisse, entscheidet über Risiken und schützt seine Urteilsfähigkeit. Jede Änderung braucht eine Person, die sie erklärt und für sie einsteht; bei Sicherheit, Datenschutz, Migrationen und öffentlicher Wirkung bleiben menschliche Entscheidung und Freigabe erhalten. „Der Mensch entscheidet“ ist ohne Zeit, Kompetenz und Einsicht eine leere Formel; zu starke Delegation kann Lernen untergraben (`concepts/11_menschliche-verantwortung.md`, §§ Kurz gesagt, So setzt man es um, Wo es endet).

**Einordnung (Annahme):** Überschneidung besteht dort, wo der Mensch Quellenwahl, Fragen und Deutung verantwortet; die klare Arbeitsteilung kann Alltagspflege erleichtern. LLM-Wiki ist jedoch keine Rechenschafts- oder Freigabeordnung: Es regelt, wer das Wiki schreibt, nicht, wer für Fehler, Risiken, Datenschutz oder Außenwirkung einsteht. „Das LLM besitzt die Wiki-Schicht“ und „das Team verantwortet das Ergebnis“ sind vereinbar, wenn man Schreibzuständigkeit von Verantwortung unterscheidet. Wird Ersteres aber als Ersatz für Prüfung und Freigabe gelesen, entsteht ein klarer Konflikt mit dem Bundle. Treffender als ein Widerspruch ist deshalb eine Unterbestimmung: Menschliche Beteiligung erscheint als Quellenkuratierung und Lesen, nicht als verbindliche Prüfpflicht. Für den Pilot sollte die Zuständigkeit für `check.md`, Entscheidungen und Abschlüsse beim Menschen bleiben.

## 3. Zusammenschau

- **Stärkste Deckung:** dauerhafte, versionierte Markdown-Dateien als Gedächtnis, kuratierte Verzeichnisse und Verweise statt Rohdumping, wiederkehrende Pflege statt einmaliger Generierung.
- **Überschuss von LLM-Wiki (Einordnung/Annahme):** ein konkreter, wiederkehrender Kreislauf aus mehrseitigem Ingest, Abfrage mit Rückfluss guter Antworten und semantischem Lint; Index und Log als ausdrückliche Betriebsartefakte. Das geht über die allgemeine Repository-Erinnerung des Bundles hinaus und ergänzt ICM um eine Wissensschicht, nicht um dessen Stufenverträge.
- **Überschuss des Bundles (Einordnung/Annahme):** Stufenverträge mit klaren Inputs und Outputs, unabhängige ausführbare Fertig-Prüfungen, menschliche Eigentümerschaft und Risikofreigaben sowie die Trennung von Fakten, Quellen und Ableitungen. Diese Punkte sind im Idea File nicht ausformuliert.
- **Widerspruch (Einordnung/Annahme):** Kein direkter Sachwiderspruch. Die Spannungen sind der Wartungsoptimismus gegenüber der Warnung vor Dokumentationsverrottung, vorverdichtete Wiederholungen gegenüber „Links statt Kopien“ und die umfassende LLM-Schreibzuständigkeit gegenüber menschlicher Prüf- und Freigabeverantwortung. Sie werden zu echten Konflikten, wenn man LLM-Wiki als Ersatz statt als ergänzende Wissensschicht einsetzt.

## 4. Pilot: vorsichtige Einschätzung (Annahme)

**Ausgangslage (belegt):** Der Pilot führt Zustand und Übergaben als Markdown mit Frontmatter, zeigt den Stand in einer generierten `UEBERSICHT.md`, führt je Lauf ein Protokoll unter `Laeufe/`, je Auftrag einen Abschlussbericht unter `Abschluesse/` und verlangt je Stufe eine `check.md`. Offene Entscheidungen blockieren, Prüfhinweise nicht (`_pilot/CONTEXT.md`, §§ Landkarte, Der Kreislauf; `_pilot/AGENTS.md`, §§ Ablauf Schritte 3–6). Fachliches Referenzmaterial gibt es dort aber noch nicht (`_pilot/_shared/CONTEXT.md`, § Geteiltes Referenzmaterial).

**Einschätzung (Annahme):** Für den jetzigen kleinen Testbetrieb bringt ein vollständiger LLM-Wiki-Ausbau wahrscheinlich wenig: Die dauerhafte Dateierinnerung, Übersicht, Laufprotokolle und Abschlüsse sind bereits vorhanden. Ein Wiki würde zusätzlich Pflege, Provenienzprüfung und die Gefahr doppelter oder veralteter Aussagen erzeugen. Ein Nutzen entstünde am ehesten, wenn über viele abgeschlossene Testaufträge hinweg wiederkehrende Fragen, Begriffe oder Lehren verdichtet werden müssten, die sich nicht schon aus den Einzelabschlüssen und der Übersicht erschließen. LLM-Wikis Stärke – Quellen integrieren, Widersprüche sichtbar machen, Fragen darauf zurückschreiben – könnte dann eine kleine, getrennte Wissensschicht unter `_pilot/` anregen.

**Vorschlag (Annahme, nicht umgesetzt):** Zuerst nur beobachten, ob solche Wiederholungen tatsächlich auftreten. Falls ja, einen klar begrenzten Versuch mit abgeschlossenen Läufen als Quellen entwerfen: auf bestehende Abschlüsse, Entscheidungen und Laufberichte verweisen statt Inhalte zu kopieren; Rohbelege, synthetisierte Wiki-Seiten und menschliche Entscheidungen getrennt halten; Index und chronologisches Log führen; defekte Links und Schemafehler mit einem lokalen Skript prüfen; Widersprüche und Lint-Funde als Vorschläge an einen Menschen geben. Der Versuch müsste an konkreten Kriterien gemessen werden, etwa Zeit für wiederkehrende Nachfragen, Zahl der Widersprüche oder Doppelungen und Review-Aufwand.

**Grenze der Übertragung (Annahme):** Ein Wiki darf im Pilot weder `check.md` ersetzen noch Entscheidungen schließen, Prüfhinweise auf „erledigt“ setzen oder originales Eingangsmaterial überschreiben. Der Pilot profitiert nach dieser Einschätzung eher von der Idee der verdichteten Lehren als von einer zusätzlichen Automatisierungsschicht.

## 5. Offene Fragen und Quellenlücken

- **offen – Evidenz:** Ausgewertet wurde die Primärquelle. Sie enthält keine kontrollierte Evaluation von Korrektheit, Wartungseinsparung, Skalierbarkeit oder Fehleranfälligkeit des Ansatzes; die Behauptung eines nahezu kostenlosen Wartungsaufwands bleibt eine Erfahrung und Erwartung des Autors.
- **offen – Begriffsumfang:** Ob „LLM-Wiki“ hier auch andere Verwendungen des Begriffs umfassen soll, ist nicht geklärt. Der Abgleich gilt für Karpathys Idea File; die Bezeichnung „vieldiskutiert“ wird in diesem Bericht weder gemessen noch als Rezeptionsaussage belegt.
- **offen – Umsetzung:** Das Idea File lässt Schema, Formate, Werkzeuge und Governance absichtlich offen. Ob ein konkreter Aufbau deterministische Prüfungen, Quellenbindung je Aussage und menschliche Freigaben vorsieht, entscheidet erst dessen Ausgestaltung; die generelle Eignung als Ersatz für solche Kontrollen ist damit nicht belegt.
- **offen – Pilotnutzen:** Die Pilot-Einschätzung ist eine begründete Annahme, keine Messung. Ob und in welchem Umfang der Pilot von einer Wiki-Schicht profitiert, wäre nur mit einem begrenzten Versuch und vorab vereinbarten Kriterien zu klären.

## Quellen

### Lokale Quellen

- `CONTEXT.md` §§ Aufbau, Wie ich lese, Was hier bewusst fehlt.
- `AGENTS.md` § Spielregeln.
- `concepts/16_interpretable-context-methodology.md` §§ Kurz gesagt, Worum es geht, So setzt man es um, Wo es endet.
- `concepts/03_kontext-kuratierung.md` §§ Worum es geht, So setzt man es um, Wo es endet.
- `concepts/04_repo-als-gedaechtnis.md` §§ Worum es geht, So setzt man es um, Wo es endet.
- `concepts/08_ausfuehrbare-pruefungen.md` §§ Kurz gesagt, Worum es geht, So setzt man es um, Wo es endet.
- `concepts/11_menschliche-verantwortung.md` §§ Kurz gesagt, Worum es geht, So setzt man es um, Wo es endet.
- `_pilot/CONTEXT.md` §§ Landkarte, Der Kreislauf.
- `_pilot/AGENTS.md` § Ablauf Schritte 3–6.
- `_pilot/_shared/CONTEXT.md` § Geteiltes Referenzmaterial.

### Externe Quellen (Abruf jeweils 2026-12-20)

- **Q1:** Andrej Karpathy, „LLM Wiki“ (GitHub Gist, Datei `llm-wiki.md`, angelegt am 4. April 2026): https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- **Q2:** Derselbe Gist als Rohfassung (Commit `ac46de1ad27f92b28ac95459c782c07f6b8c964a`): https://gist.githubusercontent.com/karpathy/442a6bf555914893e9891c11519de94f/raw/ac46de1ad27f92b28ac95459c782c07f6b8c964a/llm-wiki.md
