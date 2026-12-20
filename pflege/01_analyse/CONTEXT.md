# 01_analyse – Was ändert sich durch einen Pflegefall?

Ein Job: Die Auswirkungen eines Pflegefalls auf Struktur, Belege und typisierte
Beziehungen sichtbar machen und ein freigabefähiges Delta vorschlagen.

## Inputs

- Working: `../anfragen/<id>.md` (der Vorgang; `status: neu`).
- Reference: `../../_meta/graph.jsonl`, `../../_meta/beziehungen.md`,
  `../../_meta/schema.md`, `../../_templates/pflege-analyse.md`.
- Bei Bedarf: nur die im Auftrag genannten oder über den Graphen direkt
  benachbarten Notizen.

Nicht laden: den gesamten Workspace, unabhängige Quellen oder alle Claims.

## Process

1. **Auftrag prüfen:** `id`, `status: neu` und Auslöser lesen. Fehlt etwas
   Entscheidendes, im Analysis-Output als offene Frage festhalten; nicht raten.
2. **Einordnen:** Handelt es sich um eine neue Quelle, ein neues Konzept, eine
   geänderte Methode, einen Skill oder ein Werkzeug? Ein neues Werkzeug ist nicht
   automatisch ein neues Konzept: Prüfe, ob es ein bestehendes Konzept illustriert
   oder ein eigenständiges Muster trägt. Diese Entscheidung begründen.
3. **Strukturelle Nachbarschaft:** In `graph.jsonl` die Knoten und Kanten der
   betroffenen Konzepte und ihrer direkten Nachbarn ermitteln. Notiere, welche
   Notizen aufeinander verweisen und welche nur Navigationshilfe sind.
4. **Inhaltliche Nachbarschaft:** In `beziehungen.md` alle Zeilen finden, in
   denen eine betroffene ID als `Von` oder `Nach` vorkommt. Auch die Gegenrichtung
   lesen: Wer baut auf dem Konzept auf, wo wird es bedacht, was gerät unter
   Spannung? Fehlende oder hinfällige Beziehungen als Vorschlag markieren.
5. **Delta entwerfen:** Exakte Dateien, Aktionen und Inhalte auflisten – neue
   Quelle samt Claim, Konzeptnotiz nach Vorlage, Frontmatter, Änderungen an
   Leserouten und die Zeilen im Beziehungsregister. Keine Wissensdatei in dieser
   Stufe ändern. Ein neues Konzept bekommt die nächste freie Nummer.
6. **Analyse schreiben:** `output/<id>.md` aus der Vorlage füllen,
   `status: wartet_auf_freigabe` setzen und im Abschnitt `## Freigabe`
   `entscheidung: offen` stehen lassen. Dann stoppen und dem Menschen bzw. dem
   getrennten Prüf-Agenten die Datei nennen.

## Outputs

- `output/<id>.md`: Einordnung, strukturelle und inhaltliche Nachbarschaft,
  vorgeschlagenes Delta, Beziehungsdelta, offene Fragen, Aufwand/Risiko und
  Freigabeabschnitt.

## Check

- `python -I _tools/check.py` muss weiter `pass` liefern – der Bestand wurde in
  dieser Stufe nicht verändert.
- Der Freigabecheck ist menschlich oder ein getrennter Prüf-Agent: Sind alle
  betroffenen Konzepte erfasst, ist jede neue Beziehung begründet, und ist das
  Delta nicht größer als der Auftrag? Erst danach wird `## Freigabe` ausgefüllt.
