---
type: pflege-analyse
id: 2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen
status: vorschlag
analysiert: 2026-12-21
auftrag: "../../anfragen/2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen.md"
---
# Pflegeanalyse: Manifest-Scope der Nachkontrolle eingrenzen

## 1. Einordnung

**Werkzeugänderung an der Nachkontrolle, keine Wissensänderung.** Der Auftrag betrifft
`_tools/entscheidungen.py`. Das Manifest hasht beim Start einer Stufe 02 den gesamten
Arbeitsbaum (`_tracked_files`). Die Nachkontrolle vergleicht danach jede Datei mit diesem
Stand. Fremde Änderungen während eines Laufs werden deshalb wie eigene Abweichungen behandelt.

Der Mechanismus kann allein aus dem Manifest nicht unterscheiden, wer eine Datei geändert
hat. Eine rein dateibasierte Lösung ist daher nicht möglich. Die Analyse schlägt eine
Selbstauskunft des Vorgangs vor, die mit dem Manifest abgeglichen wird.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

- Betroffen sind `_tools/entscheidungen.py` (Funktionen `_tracked_files`, `start`,
  `nachkontrolle`) und die Regel in `pflege/CONTEXT.md`, Schritt 6.
- Die Vorlage `_templates/pflege-ergebnis.md` gibt das Feld für die Selbstauskunft vor.
- Keine Konzept-, Claim- oder Quellennotiz ist betroffen.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Keine Zeile in `_meta/beziehungen.md` ist betroffen.

## 4. Vorgeschlagenes Delta (Option C, empfohlen)

Die Nachkontrolle bekommt drei Regeln. Sie hängen an einem neuen Frontmatter-Feld
`geaenderte_dateien` in der Stufe-02-Ausgabe. Dort listet der Vorgang alle Dateien, die er
angelegt oder geändert hat.

1. Jede Datei aus `geaenderte_dateien` muss zum Delta oder zu den erlaubten Vorgangsdateien
   gehören. Sonst blockiert der Vorgang (wie bisher).
2. Jede Delta-Datei, die sich gegenüber dem Manifest geändert hat, muss in
   `geaenderte_dateien` stehen. Sonst blockiert der Vorgang. Das verhindert, dass ein Vorgang
   sein Delta still erweitert oder nicht meldet.
3. Geänderte Dateien, die weder im Delta noch in `geaenderte_dateien` stehen, sind fremd.
   Sie werden im Nachkontrollbericht aufgeführt, blockieren aber nicht.

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `_tools/entscheidungen.py` | ändern | `nachkontrolle` wendet die drei Regeln an; `_tracked_files` bleibt unverändert. Der Bericht nennt fremde Dateien getrennt. Bestehende Prüfungen `check.py` und `pruefen` werden nicht gelockert. |
| `pflege/CONTEXT.md` | ändern | Schritt 6 beschreibt die drei Regeln und das Feld `geaenderte_dateien`. |
| `_templates/pflege-ergebnis.md` | ändern | Frontmatter-Feld `geaenderte_dateien: []` mit Hinweis, dass alle angelegten oder geänderten Dateien einzutragen sind. |
| `log.md` | ändern | Eintrag für diesen Vorgang (erst in Stufe 02). |
| generierte Dateien | neu gebaut | `_meta/entscheidungen.md`, `_meta/check.md` über `_tools/index.py` und `check.py`. |

## 5. Beziehungsdelta

Keine.

## 6. Nicht ändern / offen

- **Optionen für die Entscheidung:**
  - **C (vorgeschlagen):** Selbstauskunft plus Abgleich wie oben. Ehrlich nur, wenn der Vorgang
    die Auskunft vollständig führt. Unbekannte Eigenänderungen außerhalb des Deltas bleiben
    sichtbar im Bericht, werden aber nicht blockiert, wenn der Vorgang sie nicht auflistet.
    Die Regel 2 deckt den Fall ab, dass ein Delta-Ziel unerwähnt bleibt.
  - **A:** Nur Delta-Dateien prüfen; alle anderen Änderungen gelten als fremd. Einfacher, aber
    eigene Änderungen außerhalb des Deltas würden unbemerkt bleiben.
  - **B:** Keine Änderung. Fremde Änderungen blockieren weiter; Ausweg ist ein Folgefall wie
    beim Vorgang `mast-anhang-a-aus-v1-belegen`.
- **Nicht im Delta:** die Wiederaufnahme eines blockierten Vorgangs. Heute erlaubt das Werkzeug
  von `blockiert` keinen Übergang zurück. Eine Wiederaufnahme wäre ein eigener Vorgang mit
  eigener Statusregel.
- **Bestehende Vorgänge:** Die Vorgänge, deren Stufe-02-Ausgabe kein Feld
  `geaenderte_dateien` hat, bleiben nach der alten Regel zu beurteilen. Die Regel gilt nur für
  neue Starts (`start`); bereits gestartete Manifeste behalten ihre Form.

## 7. Aufwand und Risiko

- **Umfang:** eine Funktion im Werkzeug, zwei Dokumentationsdateien, ein Log-Eintrag.
- **Prüfrisiko:** mittel. Die Regeln müssen an einem Testfall geprüft werden: Ein Vorgang mit
  fremder Datei muss durchlaufen, ein Vorgang mit unerwähnter Delta-Datei muss blockieren.
  Dafür gibt es keinen Testrahmen; die Prüfung erfolgt in Stufe 02 durch einen Probelauf auf
  einer Kopie des Arbeitsbaums oder durch einen Menschen.
- **Inhaltliches Risiko:** gering für den Bestand, da keine Wissensdatei geändert wird.
- **Abhängigkeit:** Die Regel 1 und 2 setzen voraus, dass der Vorgang seine Auskunft ehrlich
  führt. Das ist eine Vertrauensannahme, keine technische Garantie. Der Ergebnisbericht wird
  weiter von einem Menschen gelesen.

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen.md`. Die Analyse ist
die angebotene Fassung; ihre Freigabe wird nicht in diesem Dokument eingetragen.
