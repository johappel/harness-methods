---
type: pflege-analyse
id: 2026-12-21-pruefkonfiguration-links-py-befunde-im-gate
status: vorschlag
analysiert: 2026-12-21
auftrag: "../../anfragen/2026-12-21-pruefkonfiguration-links-py-befunde-im-gate.md"
---
# Pflegeanalyse: Prüfkonfiguration – links.py-Befunde im Gate

## 1. Einordnung

Konfigurationsfehler der Prüfkette, kein Wissensfehler. Ursache, geprüft am 2026-12-21 durch
Lesen von `_tools/check.py` (Funktion `check_links`) und `_tools/links.py`:

- `check.py` prüft nur Markdown-Links (Text in eckigen Klammern, Ziel in runden) in allen Dateien außer
  `_templates/` und `_tools/`. Eingaben, die in `CONTEXT.md`-Dateien als Pfad in Backticks stehen,
  prüft es nicht.
- `links.py` prüft zusätzlich diese Eingaben (`input …`). Es meldet deshalb die drei Verweise.
- `links.py` schließt `_templates` aus, nicht `_pilot/Auftraege/_vorlage`. Die Vorlage deklariert
  Eingaben, die erst bei einem Lauf entstehen.

Folge: `check.py` besteht, während `links.py` drei Befunde meldet. Der Bericht `_meta/check.md`
führt „Links und Anker“ als geprüft, obwohl die Eingaben-Prüfung nicht darin liegt.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Betroffen sind `_tools/check.py`, `_tools/links.py`, `_meta/check.md` (erzeugt) und die drei
Stellen in `_pilot/`. Keine Konzeptknoten. Der Prüfpfad steht in `pflege/02_anwenden/CONTEXT.md`
und in `_meta/schema.md`.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Relevante Zeilen: `ausfuehrbare-pruefungen` (bedacht_in `interpretable-context-methodology`:
„ein belastbares Fertig-/Nicht-fertig-Signal“) und `deterministische-leitplanken` (baut_auf
für `ausfuehrbare-pruefungen`: Gates müssen unabhängig greifen). Ein Gate, das einen Befund
übersieht, verletzt beides. Keine Zeile ändert sich.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `_tools/check.py` | ändern | Die Eingaben-Prüfung aus `links.py` wird im Gate ausgeführt. Ein Befund lässt `check.py` fehlschlagen. |
| `_tools/links.py` | ändern | Vorlagenpfade unter `_vorlage/` werden als Vorlage erkannt und von der Eingaben-Prüfung ausgenommen. Die Ausnahme steht im Code und in dieser Analyse, nicht in einer Liste im Bestand. |
| `_pilot/Auftraege/20261220-llm-wiki-abgleich/02_bearbeiten/CONTEXT.md` | nur nach Freigabe | Eingabe `01_verstehen/check.md` existiert nicht. Die Korrektur liegt beim Nutzer: Entweder die Eingabe wird auf einen bestehenden Pfad gesetzt oder die Datei wird aus dem Pilotlauf erzeugt. |
| `_meta/check.md` | neu erzeugt | Über `check.py`. |

## 5. Beziehungsdelta

Keine Zeile im Register.

## 6. Nicht ändern / offen

- **Nicht ändern:** Die Prüfkriterien für Blockzitate, Beziehungen und Pflichtfelder.
- **Nicht ändern ohne Freigabe:** Der Pilot ist Material des Nutzers. Die beiden Stellen dort
  bleiben, bis der Nutzer entscheidet, ob der Verweis korrigiert oder die Datei nachgereicht wird.
- **Offen, Entscheidung nötig:** Die Vorlagen-Ausnahme (siehe Delta) gilt für `_vorlage`.
  Alternative: Vorlagen ohne Laufzeit-Eingaben bauen. Empfehlung: Ausnahme, weil Vorlagen ihre
  Eingaben legitim beschreiben.
- **Offen:** Ob `check.py` die drei Befunde als Fehler oder als Warnung zählt. Empfehlung:
  Fehler, damit das Gate nicht grün ist, während ein Befund besteht.

## 7. Aufwand und Risiko

Zwei kleine Änderungen in den Werkzeugen. Risiko: Die Ausnahme für `_vorlage` könnte echte
Fehler verdecken, wenn eine Vorlage in ein Ist-Dokument kopiert wird. Gegenmaßnahme: Die
Ausnahme gilt nur für Pfade unter `_vorlage/`.

## Übergabe

Der aktuelle Entscheidungsstand steht im
[Entscheidungsblatt](../../entscheidungen/2026-12-21-pruefkonfiguration-links-py-befunde-im-gate.md).
Die Analyse ist die angebotene Fassung; ihre Freigabe wird nicht in diesem Dokument eingetragen.
