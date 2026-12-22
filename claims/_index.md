<!-- ERZEUGT von _tools/index.py – nicht von Hand bearbeiten. -->
# Claims

53 Notizen. Neu erzeugen mit `python -I _tools/index.py`.

| Claim | Beleglage | Status |
|---|---|---|
| [OWASP empfiehlt minimale Werkzeuge und sperrende Hooks, die die Sandbox nicht ersetzen](agent-rechte-und-hooks.md) | begrenzt | geprueft |
| [Automatisierte Fehlerbehebung mit LLM-Agenten ist ein aktives Forschungsfeld mit langfristigen, feedbackgetriebenen Aufgaben](agentische-wartung.md) | mittel | geprueft |
| [Anthropic empfiehlt für bestimmte Subagenten-Ergebnisse persistente Artefakte und nur leichte Verweise an den Lead](artefakt-uebergabe.md) | begrenzt | geprueft |
| [Das Repository autoresearch nennt keine Wissensbasis oder Wiki; eine Verbindung zum LLM-Wiki steht darin nicht](autoresearch-kein-llm-wiki-bezug.md) | begrenzt | geprueft |
| [Autoresearch verbessert einen festen, im Agentenlauf unveränderlichen Messwert in einer Schleife: Verbesserung bleibt, Rest wird verworfen](autoresearch-mechanik.md) | begrenzt | geprueft |
| [Anthropic schreibt, Agent Teams erzeugen Koordinationsaufwand und verbrauchen deutlich mehr Tokens als eine Sitzung](claude-code-teams-aufwand.md) | begrenzt | geprueft |
| [Anthropic bezeichnet Agent Teams in Claude Code als experimentell und standardmäßig deaktiviert](claude-code-teams-experimentell.md) | begrenzt | geprueft |
| [Anthropic: Jeder Subagent braucht Ziel, Ausgabeformat, Hinweise zu Werkzeugen und Quellen sowie klare Aufgabengrenzen](delegationsauftrag.md) | begrenzt | geprueft |
| [Die 39 % ROI im DORA-Bericht sind ein Rechenbeispiel aus Annahmen, kein Messergebnis](dora-roi-beispielrechnung.md) | begrenzt | geprueft |
| [DORA erwartet bei der KI-Einführung einen vorübergehenden Einbruch mit offener Tiefe und Dauer](dora-roi-j-kurve.md) | begrenzt | geprueft |
| [Höhere KI-Adoption geht bei DORA mit mehr Durchsatz und mehr Instabilität einher](durchsatz-und-instabilitaet.md) | mittel | geprueft |
| [Regressions-Evals prüfen, ob früher Gelöstes weiter gelingt, und ersetzen andere Beobachtung nicht](evals-regression.md) | begrenzt | geprueft |
| [Anthropic empfiehlt, Agenten-Evals mit 20 bis 50 Aufgaben aus echten Fehlern zu beginnen](evals-start-aus-fehlern.md) | begrenzt | geprueft |
| [Anthropic beschreibt Rechte je Aktion, etwa Kalender lesen erlaubt, Einladen nur mit Freigabe](freigabe-je-aktion.md) | begrenzt | geprueft |
| [Im OpenAI Agents SDK erhält der übernehmende Agent bei einem Handoff standardmäßig die volle Gesprächshistorie](handoff-verlauf.md) | begrenzt | geprueft |
| [OpenAI berichtet über einen vollständig agenten-generierten Codebestand – als Einzelfall mit ausdrücklich begrenzter Übertragbarkeit](harness-einzelfall.md) | begrenzt | geprueft |
| [Die Autoren von ICM berichten selbstberichtete Praktikererfahrungen aus einer selbstgewählten Community und Tests mit einer Modellfamilie; eine kontrollierte Vergleichsstudie liegt nicht vor](icm-evidenz.md) | begrenzt | geprueft |
| [ICM ist für sequenzielle, menschlich geprüfte Workflows gedacht und kein Ersatz für Multi-Agenten-Frameworks bei Echtzeit-Kollaboration, hoher Nebenläufigkeit oder komplexer automatischer Verzweigung](icm-grenzen.md) | begrenzt | geprueft |
| [ICM orchestriert mehrstufige Agentenarbeit durch Dateisystemstruktur statt durch Framework-Code](icm-methode.md) | begrenzt | geprueft |
| [ICM gliedert den Kontext in fünf Schichten, begrenzt ihn je Stufe über einen Stufenvertrag und macht jeden Zwischenstand zur bearbeitbaren Datei](icm-stufenvertrag.md) | begrenzt | geprueft |
| [Eine verlässliche Verhinderung von Prompt Injection ist nicht bekannt](injection-keine-verlaessliche-abwehr.md) | begrenzt | geprueft |
| [Private Daten, fremde Inhalte und Außenkanal zusammen ermöglichen Datenabfluss](injection-lethal-trifecta.md) | begrenzt | geprueft |
| [DORA beschreibt KI als Verstärker des vorhandenen Engineering-Systems](ki-als-verstaerker.md) | mittel | geprueft |
| [Kleine Arbeitspakete verbessern laut DORA die Produktwirkung, kosten aber etwas individuelles Tempo](kleine-batches.md) | mittel | geprueft |
| [Anthropic behandelt Kontext als endliche Aufmerksamkeitsressource und empfiehlt die kleinste hochsignale Tokenmenge](kontext-ist-endlich.md) | mittel | geprueft |
| [LangGraph ist eine Orchestrierungs-Runtime für lang laufende, zustandsbehaftete Agenten – keine Methode für Produktabsicht, Kontext oder Verifikation](langgraph-rolle.md) | mittel | geprueft |
| [LfDI MV: Datenschutzgrundsätze und menschliche Letztentscheidung gelten auch für Agenten](lfdi-grundsaetze-agenten.md) | begrenzt | geprueft |
| [LfDI MV: Zu freizügige Zugriffsrechte sind ein kaum beherrschbares Risiko](lfdi-zugriffsrechte.md) | begrenzt | geprueft |
| [LLM-Wiki beschreibt Ingest, Query und Lint als wiederkehrende Operationen mit Index und Log](llm-wiki-betrieb.md) | begrenzt | geprueft |
| [Das LLM-Wiki-Idea-File ist abstrakt und belegt keine kontrollierte Evaluation; seine Aussagen zu Wartung und Skalierung sind Erfahrungsbehauptungen](llm-wiki-grenzen.md) | begrenzt | geprueft |
| [LLM-Wiki baut aus Rohquellen ein persistentes, verlinktes Markdown-Wiki auf, statt bei jeder Frage neu zu synthetisieren](llm-wiki-kernidee.md) | begrenzt | geprueft |
| [LLM-Wiki trennt unveränderliche Rohquellen, eine vom LLM gepflegte Wiki-Schicht und ein Schema](llm-wiki-schichten.md) | begrenzt | geprueft |
| [MAST beschreibt 14 Fehlermodi von Multi-Agenten-Systemen, gegliedert in 3 übergreifende Kategorien](mast-fehlermodi.md) | begrenzt | geprueft |
| [MAST ordnet in Anhang A der Fassung v1 fünf, sechs und drei Fehlermodi den drei Kategorien zu](mast-kategorien-v1.md) | begrenzt | geprueft |
| [Die MAST-Autoren führen viele Fehler auf Systemdesign und Agentenkoordination zurück, nicht allein auf das Modell](mast-systemdesign.md) | begrenzt | geprueft |
| [MCP verlangt keine Weitergabe fremder Tokens und empfiehlt enge Scopes](mcp-enge-scopes.md) | begrenzt | geprueft |
| [OWASP empfiehlt für MCP: Ausgaben misstrauen, Definitionen festschreiben, isolieren, nicht automatisch freigeben](mcp-schutzmassnahmen.md) | begrenzt | geprueft |
| [Laut MSEval verschiebt die Wahl der Koordinationstopologie bei gleichen Aufgaben und Modellen die Scores um über 30 Punkte](mseval-topologie-streuung.md) | begrenzt | geprueft |
| [Die Stack-Overflow-Umfrage 2025 zeigt hohe KI-Nutzung bei verhaltenem Vertrauen](nutzung-und-vertrauen.md) | mittel | geprueft |
| [Anthropic beschreibt sein Research-System als Orchestrator-Worker-Aufbau mit parallelen Subagenten](orchestrator-worker.md) | begrenzt | geprueft |
| [Der Urheber der Ralph-Technik rät vom Einsatz in bestehenden Codebasen ab](ralph-grenze-bestandscode.md) | begrenzt | geprueft |
| [Die Ralph-Schleife lässt einen Agenten mit festem Auftrag wiederholt und mit frischem Kontext laufen](ralph-mechanik.md) | begrenzt | geprueft |
| [Anthropic nutzt in seinem Research-System Aufwandsregeln nach Aufgabenkomplexität](schwarm-aufwand.md) | begrenzt | geprueft |
| [Anthropic meldet einen internen Evaluationsvorteil von 90,2 % für eine Multi-Agenten-Research-Konfiguration – eine Anbieterangabe mit begrenzter Aussagekraft](schwarm-eval.md) | begrenzt | geprueft |
| [Anthropic nennt gemeinsamen Kontext und viele Abhängigkeiten als Hindernisse für Mehr-Agenten-Systeme und hält die meisten Coding-Aufgaben für weniger parallelisierbar als Recherche](schwarm-grenzen.md) | begrenzt | geprueft |
| [Mehr-Agenten-Systeme verbrauchen laut Anthropic in eigenen Daten etwa 15-mal so viele Token wie Chats](schwarm-kosten.md) | begrenzt | geprueft |
| [Anthropic beschreibt seine synchrone Subagentenausführung zum Zeitpunkt des Beitrags als einfach zu koordinieren, aber als Flaschenhals](schwarm-synchronitaet.md) | begrenzt | geprueft |
| [In Veracodes Benchmark führten 45 Prozent der KI-Codeaufgaben zu Sicherheitslücken der OWASP Top 10](sicherheit-generierter-code.md) | begrenzt | geprueft |
| [Ein Agent-Skill ist ein Verzeichnis mit einer Pflichtdatei SKILL.md, deren Frontmatter die Felder name und description verlangt](skills-als-ordner.md) | begrenzt | geprueft |
| [Agent-Skills sollen in drei Stufen geladen werden: Metadaten beim Start, Anweisungen bei Aktivierung, Ressourcen bei Bedarf](skills-laden-stufen.md) | begrenzt | geprueft |
| [Die Client-Seite empfiehlt .agents/skills/ als clientübergreifende Konvention; Claude Code nennt in seiner Skills-Dokumentation nur .claude/skills/](skills-pfade.md) | begrenzt | geprueft |
| [Ein eingefügter Text behauptet, Marketing-Leute könnten Agent-Skills bearbeiten, indem sie eine Markdown-Datei umschreiben, ohne Framework](skills-zero-boilerplate.md) | begrenzt | geprueft |
| [Spec-Driven Development ist ein aufkommendes Muster; ein allgemeiner Produktivitäts- oder Qualitätsvorsprung ist nicht belegt](spec-first-reifegrad.md) | begrenzt | geprueft |
