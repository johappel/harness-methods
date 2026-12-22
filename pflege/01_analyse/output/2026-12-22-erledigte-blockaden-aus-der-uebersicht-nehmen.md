---
type: pflege-analyse
id: 2026-12-22-erledigte-blockaden-aus-der-uebersicht-nehmen
status: vorschlag
analysiert: 2026-12-22
auftrag: "../../anfragen/2026-12-22-erledigte-blockaden-aus-der-uebersicht-nehmen.md"
---
# Pflegeanalyse: Erledigte Blockaden aus der Übersicht nehmen

## 1. Einordnung

Änderung an Werkzeug und Pflegevertrag. Kein neues Konzept, keine neue Aussage im
Wissensbestand.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Betroffen sind nur das Werkzeug, der Pflegevertrag und Entscheidungsblätter. Konzepte,
Claims und Quellen bleiben unberührt.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Keine Zeile im Beziehungsregister betroffen.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `_tools/entscheidungen.py` | ändern | Befehl `erledigt <id> --von <Name> --text <Grund> [--durch <Fall-ID>]`: nur für `blockiert`; setzt `erledigt_am`, `erledigt_von`, `erledigt_grund`, `erledigt_durch` und einen Verlaufseintrag. Die Übersicht lässt markierte Fälle aus. `pruefen` verlangt: Markierung nur bei `blockiert`, mit Datum, Name und Grund; ein genannter Fall muss existieren. |
| `pflege/CONTEXT.md` | ändern | Beschreibt Markierung und Befehl; der Agent markiert nur auf ausdrückliche Wahl eines Menschen. |
| `pflege/entscheidungen/2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen.md` | ändern | `erledigt_durch`: `2026-12-21-abschluss-manifest-scope-der-nachkontrolle`; Grund: Abschlussfall ist umgesetzt. |
| `pflege/entscheidungen/2026-12-21-mast-anhang-a-aus-v1-belegen.md` | ändern | `erledigt_durch`: `2026-12-21-nachkontrolle-mast-anhang-a-abschliessen`; Grund: Abschlussfall ist umgesetzt. |
| `pflege/entscheidungen/2026-12-21-pruefkonfiguration-links-py-befunde-im-gate.md` | ändern | `erledigt_durch`: leer; Grund: Pilot-Verweis korrigiert; die Eingaben-Prüfung läuft im Gate. |
| `pflege/entscheidungen/2026-12-21-quellenaufnahme-agenten-teams.md` | ändern | `erledigt_durch`: `2026-12-21-mast-anhang-a-aus-v1-belegen`; Grund: Die fehlenden Zählungen aus Anhang A sind nachgeholt. |
| `pflege/entscheidungen/2026-12-21-skills-as-folders-als-methode-aufnehmen.md` | ändern | `erledigt_durch`: `2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen`; Grund: Durch den Fall mit Sekundärquelle ersetzt. |
| `pflege/entscheidungen/2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen.md` | ändern | `erledigt_durch`: `2026-12-21-skills-as-folders-korrektur-der-nachkontrolle`; Grund: Bestand umgesetzt; Abweichungen im Korrekturfall dokumentiert. |
| `pflege/entscheidungen/2026-12-21-skills-as-folders-korrektur-der-nachkontrolle.md` | ändern | `erledigt_durch`: leer; Grund: Formaler Befund: Pflichtfeld fehlte beim Lauf und wurde nachgetragen. |

In den Blättern bleiben `status`, `revision` und `vorschlag_sha256` unverändert.

## 5. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| — | — | — | keine |

## 6. Nicht ändern / offen

- `blockiert` bleibt Endzustand; keine Wiederaufnahme.
- 02-Outputs der sieben Fälle bleiben unverändert.
- Eine genannte Fall-ID darf selbst blockiert sein (Kette). Maßgeblich ist der Grund,
  den der Mensch freigibt.
- Die Skills-Primärquellen sind laut Korrekturbericht nicht gegen den HTML-Quelltext
  geprüft. Das bleibt eine Beleggrenze und ist nicht Teil dieses Falls.

## 7. Aufwand und Risiko

Klein. Risiko: Ein noch offener Punkt wird ausgeblendet; dagegen stehen Pflichtgrund,
Name und Verlauf. Die Werkzeugänderung erfolgt erst **nach** `start`, damit das Manifest
sie erfasst. Der 02-Output braucht `geaenderte_dateien`. Vor dem Abschluss: je ein
Probelauf für Markierung eines blockierten und Abweisung eines anderen Falls, in einer
Kopie des Arbeitsbaums.

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-22-erledigte-blockaden-aus-der-uebersicht-nehmen.md`. Die Analyse ist die angebotene Fassung; ihre
Freigabe wird nicht mehr in diesem Dokument eingetragen.
