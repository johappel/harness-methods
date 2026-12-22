---
type: pflege-auftrag
id: 2026-12-21-quellenaufnahme-agenten-teams
titel: "Quellenaufnahme Agenten-Teams"
status: eingegangen
erstellt: 2026-12-21
ausloeser: "Recherche aus der Session am 2026-12-21 zu Agenten-Teams, Handoffs und Peer-Koordination; anschließend bestätigt: Pflegefall für die Quellenaufnahme anlegen. Hängt an 2026-12-21-agenten-teams-und-uebergaben (Entscheidung noch offen)."
betroffen: [agenten-schwaerme, graph-orchestrierung]
---
# Pflegeauftrag: Quellenaufnahme Agenten-Teams

## Auslöser und Beobachtung

Der Pflegefall [Agenten-Teams und Übergaben](../anfragen/2026-12-21-agenten-teams-und-uebergaben.md)
verlangt ein Konzept über Peer-Teams und Handoffs. Dafür fehlt im Bestand eine
Quelle. Eine Recherche am 2026-12-21 hat Kandidaten gefunden. Nur die Abstracts
der drei arXiv-Preprints wurden gelesen; die übrigen Angaben stammen aus
Suchauszügen oder der Anbieterdokumentation und sind noch nicht im Volltext
geprüft.

Kandidaten für die Aufnahme:

1. **MSEval**, arXiv 2607.27877 (Ren u. a., Juli 2026): Koordinationstopologie
   bei Multi-Agenten-Codeerstellung; 10 Projekte, 100 Läufe. Preprint.
2. **MAST**, arXiv 2503.13657 (Cemri, Pan u. a.): Fehlertaxonomie für
   Multi-Agenten-Systeme mit 14 Fehlermodi, darunter Fehlabstimmung zwischen
   Agenten. Preprint, mehrere Versionen.
3. **Claude Code Agent Teams**, Anbieterdokumentation
   (code.claude.com/docs/en/agent-teams): gemeinsame Aufgabenliste, direkte
   Teammate-Kommunikation, bekannte Grenzen, experimenteller Status.
4. **OpenAI Agents SDK, Handoffs**, Anbieterdokumentation
   (openai.github.io/openai-agents-python/handoffs/): Übergabe der
   Antwortverantwortung, Kontextweitergabe, Abgrenzung zu „Agents as tools“.

Nicht zur Aufnahme vorgeschlagen, weil die Beleglage schwächer ist: ChatDev
(Autorenangaben ohne Kontrollgruppe), Drittanbieter-Guides zu Teams, ein
academia.edu-Dokument, das wie eine Kopie wirkt.

## Gewünschte Wirkung

Der Bestand bekommt für jede aufgenommene Quelle eine Quellennotiz nach
Vorlage, einen wörtlichen Rohauszug unter `sources/raw/` und die zugehörigen
Claims, jeweils mit `beleglage` gemäß Schema. Die Quellen sollen so
aufgenommen werden, dass ein späteres Konzept „Agenten-Teams und Übergaben“
darauf aufbauen kann. Ausdrücklich nicht: kein Konzept in diesem Lauf, keine
Beziehungszeilen, keine Änderung an 14, 15 oder an bestehenden Claims.

## Bekannte betroffene Dateien

- `sources/<key>.md` und `sources/raw/<key>.md` je Quelle (neu)
- `claims/` für die belegten Aussagen je Quelle (neu)
- `sources/CONTEXT.md` und `claims/_index.md` (generiert, nicht von Hand)

## Grenzen

- Nur die vier genannten Kandidaten; weitere Quellen brauchen einen eigenen
  Auftrag.
- Rohauszüge werden aus dem Volltext kopiert, nicht aus Suchauszügen oder dem
  Gedächtnis. Liegt der Volltext nicht vor, bleibt die Quelle als Lücke markiert.
- Preprints bekommen `beleglage: begrenzt`, solange kein unabhängiges Peer-Review
  und kein Volltext-Nachweis vorliegen.
- Die Auswahl der Kandidaten und die Freigabe liegen bei einem Menschen oder
  einem getrennt benannten Prüf-Agenten.
