---
type: pflege-analyse
id: 2026-12-21-abschluss-manifest-scope-der-nachkontrolle
status: vorschlag
analysiert: 2026-12-21
auftrag: "../../anfragen/2026-12-21-abschluss-manifest-scope-der-nachkontrolle.md"
---
# Pflegeanalyse: Abschluss Manifest-Scope der Nachkontrolle

## 1. Einordnung

**Reine Dokumentation, keine Wissens- oder Werkzeugänderung.** Der Ursprungsvorgang
[Manifest-Scope der Nachkontrolle eingrenzen](../../entscheidungen/2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen.md)
hat seine Änderung an `_tools/entscheidungen.py`, `pflege/CONTEXT.md` und
`_templates/pflege-ergebnis.md` umgesetzt und im Probelauf geprüft. Seine Nachkontrolle lief
nach der alten Regel, weil das Manifest vor der Änderung entstand. Drei fremde untracked Dateien
eines parallelen Vorgangs setzten ihn auf `blockiert`.

Dieser Folgefall startet mit dem neuen Startcode. Sein Manifest trägt `nachkontrolle_version: 2`.
Fremde Dateien werden dann nur als Hinweis gemeldet. Die Nachkontrolle des Folgefalls prüft nur
die Dateien, die er selbst listet.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

- Betroffen sind nur die Stufe-02-Ausgabe des Ursprungsvorgangs (Verweis) und das Log.
- Keine Konzept-, Claim-, Quellen- oder Beziehungsnotiz ist betroffen.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Keine Zeile in `_meta/beziehungen.md` ist betroffen.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `pflege/02_anwenden/output/2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen.md` | ändern | Im Abschnitt „Nachkontrolle: blockiert“ einen Satz ergänzen: Der Abschluss wird im Folgefall `2026-12-21-abschluss-manifest-scope-der-nachkontrolle` dokumentiert. Der Status bleibt `blockiert`. |
| `pflege/02_anwenden/output/2026-12-21-abschluss-manifest-scope-der-nachkontrolle.md` | neu | Ergebnisbericht des Folgefalls mit `geaenderte_dateien` (alle Dateien dieser Liste). |
| `log.md` | ändern | Eintrag für den Folgefall anhängen. |
| generierte Dateien | neu gebaut | `_meta/entscheidungen.md`, `_meta/check.md` über `_tools/index.py` und `check.py`; nicht von Hand. |

## 5. Beziehungsdelta

Keine.

## 6. Nicht ändern / offen

- **Ursprungsvorgang bleibt `blockiert`.** Seine Statusdatei wird nicht angefasst; das Werkzeug
  hebt diesen Status nicht auf.
- **Werkzeug unverändert.** `_tools/entscheidungen.py` und die Regeln in `pflege/CONTEXT.md` bleiben
  so, wie sie freigegeben wurden.
- **Paralleler Vorgang unangetastet.** Die Dateien `skills-as-folders-korrektur-der-nachkontrolle`
  werden weder verändert noch gelistet. Sie sind fremde Änderungen und werden nur als Hinweis gemeldet.
- **Offen:** Der parallele Vorgang bearbeitet dieselbe Nachkontrolle. Ob seine Änderungen mit den
  freigegebenen Regeln zusammenpassen, ist nicht geprüft. Das muss vor weiteren Werkzeugänderungen
  abgestimmt werden.

## 7. Aufwand und Risiko

- **Umfang:** ein Verweissatz, ein Ergebnisbericht, ein Log-Eintrag.
- **Betroffene Leserouten:** keine.
- **Prüfrisiko:** gering. `check.py` und `pruefen` müssen bestehen.
- **Risiko durch fremde Änderungen:** Ändert der parallele Vorgang während des Laufs eine Datei, die im
  Delta dieses Folgefalls liegt, blockiert die Nachkontrolle. Dann bleibt nur ein weiterer Folgefall.

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-21-abschluss-manifest-scope-der-nachkontrolle.md`. Die Analyse ist die
angebotene Fassung; ihre Freigabe wird nicht in diesem Dokument eingetragen.
