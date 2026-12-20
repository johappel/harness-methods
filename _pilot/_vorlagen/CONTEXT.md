# Vorlagen

Diese Dateien werden kopiert und ausgefüllt, nicht in ihrer Rolle als Vorlage
verändert. Felder im Frontmatter sind die Maschinenlesbarkeit; die Abschnitte
darunter tragen den Inhalt.

| Vorlage | Wofür | Ablage |
|---|---|---|
| [eingang.md](eingang.md) | neuer Auftrag, Frage oder Bericht von außen | `Eingang/neu/<id>.md` |
| [entscheidung.md](entscheidung.md) | blockierende Frage an einen Menschen | `Entscheidungen/offen/<auftrag-id>--<thema>.md` |
| [pruefhinweis.md](pruefhinweis.md) | nicht blockierende Unsicherheit mit Ort | `Pruefhinweise/offen/<auftrag-id>--<nr>.md` |
| [abschlussbericht.md](abschlussbericht.md) | Abschluss eines Auftrags | `Abschluesse/<auftrag-id>.md` |
| [lauf.md](lauf.md) | Protokoll eines Laufs | `Laeufe/<YYYYMMDD-HHMMSS>.md` |

Auftragsstufen entstehen nicht aus einer einzelnen Datei, sondern aus der
Kopie von `Auftraege/_vorlage/`.

Für einen Übernahmevorschlag gelten die Pflege-Vorlagen des Wissens-Bundles
(`_templates/pflege-auftrag.md`, `_templates/pflege-analyse.md`) und der
Ablauf in [pflege/CONTEXT.md](../../pflege/CONTEXT.md). Sie werden nicht in
diesen Ordner kopiert.

Ein Mensch beantwortet eine offene Entscheidung, indem er im selben Dokument
den Abschnitt „Antwort des Menschen“ ausfüllt und oben `status: entschieden`
setzt. Beim Prüfhinweis heißt der Wert `status: erledigt`. Der nächste Lauf
verschiebt die beantwortete Datei in den passenden Unterordner.
