---
type: relation-register
titel: "Inhaltliche Beziehungen zwischen den Konzepten"
status: aktuell
aktualisiert: 2026-12-22
---
# Inhaltliche Beziehungen zwischen den Konzepten

**Kuratierte Sinnebene, nicht der ICM-Strukturgraph.** Dieses Register ist eine
redaktionelle, typisierte Ebene über den Konzeptnotizen; es wird nicht aus der
Ordnerstruktur abgeleitet. Den automatisch aus Markdown-Links erzeugten
ICM-Linkgraphen zeigt [viz.html](viz.html); seine Rohdaten stehen in
[graph.jsonl](graph.jsonl) und entstehen mit `_tools/links.py` und `_tools/viz.py`.

Die „Verwandten Konzepte“ am Ende einer Notiz sind Navigationshilfen; hier steht,
*wie* ein Konzept auf ein anderes bezogen ist und warum. Jede Zeile ist eine
Behauptung über eine Beziehung; die Gegenrichtung wird in der Visualisierung
automatisch abgeleitet.

## Bedeutung der Typen

- **baut_auf** – Von A nach B: A braucht B als Grundlage, Voraussetzung oder
  Konkretisierung. Ohne B fehlt A eine tragende Annahme.
- **bedacht_in** – Von A nach B: A ist ein Querschnittsanliegen, das in B
  bewusst mitgedacht und mitgestaltet werden muss.
- **verstaerkt** – Von A nach B: A macht B wirksamer oder robuster; die
  Beziehung kann wechselseitig gedacht werden, wird aber hier gerichtet notiert.
- **spannt** – Zwischen A und B: Es gibt ein echtes Abwägungs- oder
  Spannungsverhältnis, das nicht durch eine einfache Regel verschwindet.

Die Visualisierung wird mit `python -I _tools/index.py` aus dieser Tabelle
erzeugt: [beziehungen.html](beziehungen.html). Die [statische Vorschau](beziehungen-vorschau.png)
ist nur ein Screenshot zur schnellen Durchsicht; maßgeblich sind dieses Register
und die daraus erzeugten Dateien. Die generierten Dateien nicht von Hand bearbeiten.

## Beziehungen

| Von | Typ | Nach | Warum |
|---|---|---|---|
| spec-first | baut_auf | produktabsicht | Die Spezifikation macht die Produktabsicht prüfbar; ohne geklärten Nutzen bleibt sie eine Formalie. |
| kontext-kuratierung | baut_auf | spec-first | Ziel, Abnahmekriterien und Nicht-Ziele bestimmen, welcher Kontext überhaupt relevant ist. |
| kontext-kuratierung | baut_auf | repo-als-gedaechtnis | Gerade rechtzeitig abrufbarer Kontext braucht ein versioniertes, navigierbares Repository-Gedächtnis. |
| spec-first | baut_auf | repo-als-gedaechtnis | Eine lebende Spezifikation braucht einen versionierten Ort, an dem Entscheidungen und Änderungen nachvollziehbar bleiben. |
| ausfuehrbare-pruefungen | baut_auf | spec-first | Abnahmekriterien und Beispiele aus der Spezifikation liefern die erwarteten Prüfsignale. |
| kleine-batches | baut_auf | architektur-invarianten | Kleine Scheiben lassen sich nur sicher schneiden, wenn Schnittstellen und Abhängigkeitsgrenzen die Änderung lokal halten. |
| kleine-batches | baut_auf | ausfuehrbare-pruefungen | Schnelle Rückmeldung macht kleine Änderungen prüfbar und verhindert, dass Prüflast die Batches wieder vergrößert. |
| ausfuehrbare-pruefungen | baut_auf | deterministische-leitplanken | Verlässliche Gates brauchen Werkzeuge, die Prüfungen unabhängig von der Stimmung des Agenten erzwingen. |
| autonomiestufen | baut_auf | deterministische-leitplanken | Mehr Autonomie setzt mechanisch begrenzte Rechte, Sandbox und Eskalationsregeln voraus. |
| autonomiestufen | baut_auf | ausfuehrbare-pruefungen | Ein Agent kann nur dort unbeaufsichtigt arbeiten, wo ein belastbares Bestehen/Fehlschlagen-Signal existiert. |
| pflege-durch-reparatur | baut_auf | ausfuehrbare-pruefungen | Gezielte Reparatur braucht Reproduktion und Regressionstests, die das gewünschte Verhalten festhalten. |
| pflege-durch-reparatur | baut_auf | architektur-invarianten | Grenzen und Invarianten zeigen, was eine lokale Änderung erhalten muss und wo eine Ersetzung tragfähig ist. |
| pflege-durch-reparatur | baut_auf | repo-als-gedaechtnis | Entscheidungen, bekannte Schulden und frühere Pläne sind der Kontext, aus dem Pflege ihre Nebenwirkungen abschätzt. |
| wirkung-statt-output | baut_auf | produktabsicht | Wirkungsmessung braucht eine vorher definierte Nutzer- oder Produktabsicht als Maßstab. |
| produktabsicht | verstaerkt | spec-first | Eine geschärfte Produktabsicht verbessert die Qualität der Spezifikation, weil Prioritäten, Nicht-Ziele und Erfolgssignale klarer werden. |
| sicherheit-als-pflichtpruefung | bedacht_in | spec-first | Sicherheitsanforderungen, Datenklassen und Missbrauchsszenarien gehören in die Spezifikation, nicht ans Ende. |
| sicherheit-als-pflichtpruefung | bedacht_in | architektur-invarianten | Vertrauensgrenzen und Datenflüsse müssen in der Architektur sichtbar sein, damit Prüfungen greifen. |
| sicherheit-als-pflichtpruefung | bedacht_in | deterministische-leitplanken | Keine Produktionszugänge, keine Geheimnisse im Repo und Paketregeln werden als harte Leitplanken erzwungen. |
| sicherheit-als-pflichtpruefung | bedacht_in | autonomiestufen | Risiko, Datenzugriff und Schadenshöhe bestimmen, welche Autonomiestufe vertretbar ist. |
| sicherheit-als-pflichtpruefung | bedacht_in | ausfuehrbare-pruefungen | Secret-, Abhängigkeits- und statische Sicherheitsprüfungen werden Teil der ausführbaren Prüfkette. |
| sicherheit-als-pflichtpruefung | bedacht_in | pflege-durch-reparatur | Patchzyklen, Abhängigkeitshygiene und technische Schulden müssen sicherheitspriorisiert gepflegt werden. |
| menschliche-verantwortung | bedacht_in | autonomiestufen | Autonomieentscheidungen brauchen einen benannten Eigentümer und menschliche Freigabe für hohe Risiken. |
| menschliche-verantwortung | bedacht_in | ausfuehrbare-pruefungen | Ob Tests die Absicht treffen und ob Änderungen an ihnen statthaft sind, bleibt menschliches Urteil. |
| menschliche-verantwortung | bedacht_in | wirkung-statt-output | Wirkungsmessung muss Prüfzeit, Lernen und Expertise erhalten und darf Menschen nicht auf Output trimmen. |
| menschliche-verantwortung | bedacht_in | pflege-durch-reparatur | Pflege braucht Eigentümerschaft, Erklärbarkeit und Lernzeit, sonst wird Aufräumen zur beliebigen Churn. |
| deterministische-leitplanken | verstaerkt | architektur-invarianten | Linter, strukturelle Tests und CI machen Architekturregeln dauerhaft wirksam statt nur dokumentiert. |
| ausfuehrbare-pruefungen | verstaerkt | architektur-invarianten | Ausführbare strukturelle Tests und schnelle Prüfungen halten die Grenzen auch nach vielen Agentenläufen stabil. |
| kontext-kuratierung | verstaerkt | ausfuehrbare-pruefungen | Kurzer, aufgabenbezogener Kontext mit den genauen Prüfbefehlen senkt Fehlversuche und macht Prüfläufe gezielter. |
| repo-als-gedaechtnis | verstaerkt | kontext-kuratierung | Kurze Einstiegskarten, benannte Pfade und versionierte Pläne machen das selektive Laden erst effizient. |
| kleine-batches | verstaerkt | wirkung-statt-output | Kleine Scheiben verringern Rework und machen die Wirkung von Änderungen schneller sichtbar. |
| kontext-kuratierung | spannt | repo-als-gedaechtnis | Mehr versioniertes Wissen ist nicht automatisch besserer Kontext: Auswahl, Aktualität und Auffindbarkeit müssen gegen Überladung ausbalanciert werden. |
| deterministische-leitplanken | spannt | autonomiestufen | Harte Regeln ermöglichen Autonomie, begrenzen sie aber auch; zu viele Ausnahmen oder Verbote ersticken legitime Arbeit. |
| kleine-batches | spannt | wirkung-statt-output | Kleine Batches verbessern Produktwirkung und Reibung, können aber den gefühlten persönlichen Durchsatz senken; Erfolg darf nicht nur am Individualtempo gemessen werden. |
| ausfuehrbare-pruefungen | spannt | pflege-durch-reparatur | Eine Schleife mit festem Auftrag und Commit-Gate ist schnell, kann auf bestehendem Code aber Verhalten ändern, das kein Test festhält. Der Urheber rät dafür ab; Abwägung statt einfacher Regel. |
| graph-orchestrierung | baut_auf | ausfuehrbare-pruefungen | Persistente Schleifen und Verzweigungen brauchen Tests und Evaluationen, sonst schleppen Zustände Fehler über viele Schritte weiter. |
| kontext-kuratierung | bedacht_in | graph-orchestrierung | Checkpoints, Nachrichtenverlauf und Werkzeugergebnisse können den Kontext fluten; auch eine Runtime braucht Auswahl, Verdichtung und Begrenzung. |
| deterministische-leitplanken | bedacht_in | graph-orchestrierung | Werkzeuge, Budgets und Übergänge brauchen harte Berechtigungen und Abbruchregeln, nicht nur Modellvertrauen. |
| sicherheit-als-pflichtpruefung | bedacht_in | graph-orchestrierung | Werkzeugzugriff, Geheimnisse und Persistenz müssen pro Knoten und Laufzeit isoliert und geprüft werden. |
| menschliche-verantwortung | bedacht_in | graph-orchestrierung | Human-in-the-loop-Unterbrechungen brauchen klare Eigentümer und Freigabekriterien für sensible Zustandsänderungen. |
| agenten-schwaerme | baut_auf | kontext-kuratierung | Getrennte Agentenkontexte entlasten den Lead nur, wenn jeder Teilauftrag knapp, vollständig und auf sein Ergebnisformat kuratiert ist. |
| agenten-schwaerme | baut_auf | ausfuehrbare-pruefungen | Parallele oder getrennte Agentenbeiträge werden erst integrierbar, wenn Tests und Abnahmekriterien sie unabhängig prüfen. |
| sicherheit-als-pflichtpruefung | bedacht_in | agenten-schwaerme | Mehr Agenten mit Werkzeugzugriff vergrößern die Angriffsfläche; Rechte, Datenzugriffe und Budgets müssen pro Agent und Pfad begrenzt sein. |
| deterministische-leitplanken | bedacht_in | agenten-schwaerme | Konkurrierende Agenten brauchen mechanische Grenzen für Dateien, Werkzeuge und Budgets; Anweisungen ersetzen keine Sperren. |
| menschliche-verantwortung | bedacht_in | agenten-schwaerme | Auch bei vielen Agenten braucht es einen benannten Eigentümer, der Zuschnitt, Freigabe und Ergebnis verantwortet. |
| interpretable-context-methodology | baut_auf | kontext-kuratierung | ICM schneidet den Kontext je Stufe über Stufenverträge zu und trennt stabiles Referenzmaterial von Arbeitsartefakten; ohne diese Kuratierung tragen die Ordner keine Orientierung. |
| interpretable-context-methodology | baut_auf | repo-als-gedaechtnis | Ordner, Markdown-Dateien und versionierbare Zwischenstände sind bei ICM Zustand und Übergabe; das Repository ist sein Orchestrierungsmedium. |
| ausfuehrbare-pruefungen | bedacht_in | interpretable-context-methodology | Auch eine Stufenfolge braucht ein belastbares Fertig-/Nicht-fertig-Signal; lokale Skripte können mechanische Prüfungen übernehmen, menschliche Sichtprüfung allein trägt nicht alle Abnahmekriterien. |
| menschliche-verantwortung | bedacht_in | interpretable-context-methodology | ICM macht jeden Stufenoutput zur les- und bearbeitbaren Datei und setzt Prüfung an den Stufengrenzen voraus; Verantwortung ist Teil der Methode, nicht Nacharbeit. |
| interpretable-context-methodology | spannt | graph-orchestrierung | ICM ist sequenziell und dateibasiert; eine Graph-Runtime lohnt sich für Nebenläufigkeit, automatische Verzweigungen und Ausführungsgarantien. Die Wahl bleibt eine Abwägung, keine pauschale Ersetzung. |
| llm-wiki | baut_auf | kontext-kuratierung | LLM-Wiki setzt kuratierte Rohquellen, einen Index und ausgewählte Seiten voraus und ist selbst ein Muster wiederkehrender Wissens-Kuratierung. |
| llm-wiki | baut_auf | repo-als-gedaechtnis | Das persistente Wiki lebt von versionierten Markdown-Dateien und ist ein spezielles Repository-Gedächtnis. |
| ausfuehrbare-pruefungen | bedacht_in | llm-wiki | LLM-Lint ist eine Modellprüfung; wo Genauigkeit zählt, braucht auch ein LLM-Wiki unabhängige reproduzierbare Fertig-/Nicht-fertig-Signale. |
| menschliche-verantwortung | bedacht_in | llm-wiki | Der Mensch kuratiert Quellen und trägt Verantwortung; die Schreibzuständigkeit des LLM ersetzt keine Prüfung und Freigabe. |
| deterministische-leitplanken | bedacht_in | llm-wiki | Ein schreibender Wiki-Agent braucht Grenzen, Rechte und Schutzregeln; ein Schema allein erzwingt sie nicht. |
| interpretable-context-methodology | spannt | llm-wiki | ICM orchestriert Arbeit in nummerierten Stufen mit expliziten Prüfgrenzen; LLM-Wiki akkumuliert Wissen in einer vom LLM gepflegten Schicht. Als ergänzende Wissensschicht kombinierbar, trägt es allein keine Stufenverträge. |
| interpretable-context-methodology | spannt | skills-as-folders | ICM legt Reihenfolge, Übergaben und Prüfstellen in die Ordnerstruktur; ein Skill legt nur eine Fähigkeit ab. Für Abläufe mit Freigaben braucht es Stufen, für wiederkehrende Einzelfähigkeiten sind Skills passender. Abwägung, keine Ersetzung. |
| skills-as-folders | baut_auf | kontext-kuratierung | Ein Skill wird nur geladen, wenn seine Beschreibung zur Aufgabe passt; die Auswahl hängt an deren Kuratierung. |
| deterministische-leitplanken | bedacht_in | skills-as-folders | Eine SKILL.md ist Anweisung und keine Sperre; Skripte im Skill brauchen mechanische Grenzen. |
| menschliche-verantwortung | bedacht_in | skills-as-folders | Skills, die Entwürfe für öffentliche Kanäle erzeugen, brauchen Freigabe vor Veröffentlichung. |
| agenten-teams | baut_auf | agenten-schwaerme | Ob mehr als ein Agent nötig ist, wird zuerst entschieden; dann die Koordinationsform. |
| agenten-teams | baut_auf | kontext-kuratierung | Jede Übergabe entscheidet, welcher Kontext mitwandert. |
| menschliche-verantwortung | bedacht_in | agenten-teams | Wechselnde oder verteilte Steuerung braucht einen benannten Eigentümer. |
| deterministische-leitplanken | bedacht_in | agenten-teams | Selbst zugewiesene Aufgaben brauchen mechanische Grenzen für Dateien, Werkzeuge und Budgets. |
| menschliche-verantwortung | bedacht_in | produktabsicht | Ziele setzen und über Risiken entscheiden bleibt Aufgabe des Teams; eine Produktabsicht braucht jemanden, der für sie einsteht. |
| sicherheit-als-pflichtpruefung | bedacht_in | produktabsicht | Datenschutz- und Sicherheitsrahmen gehören zu den Grenzen, die schon mit der Absicht gezogen werden. |
| kleine-batches | verstaerkt | produktabsicht | Jede kleine Scheibe gibt Gelegenheit, das Erfolgssignal zu prüfen und die Annahme zu ändern oder zu stoppen. |
| kontext-kuratierung | baut_auf | produktabsicht | Erst die Absicht sagt, welche Information für einen Auftrag zählt. |
| prompt-injection | baut_auf | deterministische-leitplanken | Der Schutz hängt an erzwungenen Grenzen, nicht an Anweisungen. |
| prompt-injection | bedacht_in | autonomiestufen | Die Kombination der Fähigkeiten begrenzt die vertretbare Autonomie. |
| prompt-injection | bedacht_in | kontext-kuratierung | Jeder geladene Fremdinhalt ist ein möglicher Angriffsweg. |
| konnektoren-und-rechte | baut_auf | deterministische-leitplanken | Rechte und Freigaben müssen vom Werkzeug durchgesetzt werden. |
| konnektoren-und-rechte | bedacht_in | autonomiestufen | Schreibrechte bestimmen, welche Autonomie vertretbar ist. |
| prompt-injection | bedacht_in | konnektoren-und-rechte | Ein Postfach-Konnektor bringt fremde Inhalte und Außenkanal zusammen. |
| datenklassen | bedacht_in | konnektoren-und-rechte | Die Datenklasse entscheidet, was angebunden werden darf. |
| datenklassen | bedacht_in | kontext-kuratierung | Geladener Kontext ist Datenverarbeitung. |
| menschliche-verantwortung | bedacht_in | konnektoren-und-rechte | Handeln nach außen braucht eine verantwortliche Person. |
| agenten-evals | baut_auf | ausfuehrbare-pruefungen | Evals brauchen ein belastbares Bestehen/Fehlschlagen-Signal. |
| agenten-evals | bedacht_in | skills-as-folders | Eine Skill-Änderung kann Verhalten unbemerkt verschlechtern. |
