---
type: pflege-analyse
id: 2026-12-21-nachkontrolle-mast-anhang-a-abschliessen
status: vorschlag
analysiert: 2026-12-21
auftrag: "../../anfragen/2026-12-21-nachkontrolle-mast-anhang-a-abschliessen.md"
---
# Pflegeanalyse: Nachkontrolle MAST Anhang A abschliessen

## 1. Einordnung

**Reine Dokumentation, keine Wissensänderung.** Der Ursprungsfall hat seine Inhalte umgesetzt
und geprüft. Nur die Nachkontrolle ist an einer Abweichung des Manifest-Vergleichs gescheitert:
Drei fremde untracked Dateien des Vorgangs `skills-as-folders-mit-sekundaerquelle-aufnehmen`
entstanden während des Laufs. Diese Dateien gehören nicht zum Delta des Ursprungsfalls.

Der Folgefall startet einen neuen Manifest-Lauf. Ab dem Start zählen nur Änderungen, die danach
entstehen. Die fremden Dateien gehören dann zur Ausgangslage. Der Folgefall ändert keinen
Inhalt des Bestands.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

- Betroffen sind nur die Stufe-02-Ausgabe des Ursprungsfalls und das Log. Keine Notiz, kein
  Claim und keine Quelle ist betroffen.
- Die Ausgabe des Ursprungsfalls verlinkt bereits auf sein Entscheidungsblatt und seine Analyse.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Keine Zeile in `_meta/beziehungen.md` ist betroffen.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `pflege/02_anwenden/output/2026-12-21-mast-anhang-a-aus-v1-belegen.md` | ändern | Im Abschnitt „Nachkontrolle: blockiert“ einen Satz ergänzen: Der Abschluss wird im Folgefall `2026-12-21-nachkontrolle-mast-anhang-a-abschliessen` dokumentiert. Der Status bleibt `blockiert`. |
| `pflege/02_anwenden/output/2026-12-21-nachkontrolle-mast-anhang-a-abschliessen.md` | neu | Ergebnisbericht des Folgefalls: Ausgangslage, Start-Manifest, Nachkontrolle, Prüfungen, offener Scope-Punkt. |
| `log.md` | ändern | Eintrag für den Folgefall anhängen. |
| generierte Dateien | neu gebaut | `_meta/entscheidungen.md`, `_meta/check.md` über `_tools/index.py` und `check.py`; nicht von Hand. |

## 5. Beziehungsdelta

Keine.

## 6. Nicht ändern / offen

- **Ursprungsfall bleibt `blockiert`.** Das Werkzeug kann diesen Zustand nicht aufheben. Der
  Folgefall dokumentiert den Abschluss, ändert aber die Statusdatei des Ursprungsfalls nicht.
- **Fremde Dateien bleiben unangetastet.** Der Folgefall löscht, verschiebt und ändert keine
  der drei Dateien des Vorgangs `skills-as-folders-mit-sekundaerquelle-aufnehmen`.
- **Scope des Manifests (offen, eigener Pflegefall):** `_tracked_files` erfasst den gesamten
  Arbeitsbaum. Dadurch zählt jede fremde Änderung während eines Laufs als Abweichung. Eine
  Einschränkung auf die Dateien des Falls wäre eine Änderung am Werkzeug und braucht eine eigene
  Analyse und Freigabe.
- **Blockade im Ursprungsfall durch Werkzeugstand:** Ein Wiederstart der Nachkontrolle ist nach
  `blockiert` nicht vorgesehen. Auch das ist Teil des offenen Scope-Punkts.

## 7. Aufwand und Risiko

- **Umfang:** eine Zeile in der Ausgabe des Ursprungsfalls, ein neuer Ergebnisbericht, ein
  Log-Eintrag.
- **Betroffene Leserouten:** keine.
- **Prüfrisiko:** gering. Die Prüfungen laufen erneut; `check.py` und `pruefen` müssen bestehen.
- **Risiko durch fremde Änderungen:** Ändert sich der fremde Vorgang während des Folgefall-Laufs,
  blockiert die Nachkontrolle erneut. Dann bleibt nur der Scope-Punkt als Ausweg.

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-21-nachkontrolle-mast-anhang-a-abschliessen.md`. Die Analyse ist
die angebotene Fassung; ihre Freigabe wird nicht in diesem Dokument eingetragen.
