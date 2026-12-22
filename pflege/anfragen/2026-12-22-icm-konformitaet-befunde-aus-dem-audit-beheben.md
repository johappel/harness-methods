---
type: pflege-auftrag
id: 2026-12-22-icm-konformitaet-befunde-aus-dem-audit-beheben
titel: "ICM-Konformitaet: Befunde aus dem Audit beheben"
status: eingegangen
erstellt: 2026-12-22
ausloeser: "Lesende ICM-Pruefung des Repos am 2026-12-22 im Chat"
betroffen: []
---
# Pflegeauftrag: ICM-Konformitaet: Befunde aus dem Audit beheben

## Auslöser und Beobachtung

Lesende Prüfung am 2026-12-22 gegen die Invarianten und den Kaltstart-Test des
Skills `icm-architect` (ICM, arXiv:2603.16021). Generatoren liefen dabei auf
einer Kopie. Befunde:

1. [Landkarte](../../CONTEXT.md) nennt 17 Konzepte und 54 Beziehungen; vorhanden
   sind 18 und 58. Keine Route führt zu Konzept 18.
2. `_meta/graph.jsonl` fehlt die Kante `concepts/_index.md` →
   `concepts/18_skills-as-folders.md`; `_tools/check.py` meldet trotzdem `pass`.
3. `_pilot/_tools/uebersicht.py` meldet „wartet auf Freigabe“, sobald das Feld
   `uebernahme` gefüllt ist, auch wenn der Fall `umgesetzt` ist.
4. Die Pflege-Stufen laden nach grober Schätzung aus Dateigrößen 16.000 bis
   20.000 Tokens statt unter etwa 8.000.
5. `_tools/`, `_templates/`, `_meta/`, `pflege/anfragen/`,
   `pflege/entscheidungen/` und `sources/raw/` beschreiben sich nicht selbst.
6. Die Stufenverträge der Pilot-Auftragsvorlage haben keinen Abschnitt `## Check`.
7. `AGENTS.md` enthält Gate-Regeln und liegt über 800 Tokens (Schätzung);
   eine begründete Abweichung ist nirgends vermerkt.
8. Bei Status `blockiert` ist nicht erkennbar, ob ein Folgefall den Punkt
   erledigt hat.

## Gewünschte Wirkung

Die falschen Angaben sind korrigiert und die Prüfung erkennt einen veralteten
Linkgraphen. Wo der Bestand bewusst von ICM abweicht, steht das begründet in der
nächsten Vertragsdatei. Keine inhaltliche Änderung an Konzepten, Claims, Quellen
oder Beziehungen, keine Umstrukturierung.

## Bekannte betroffene Dateien

- `CONTEXT.md`
- `_tools/check.py`
- `_pilot/_tools/uebersicht.py`
- `pflege/CONTEXT.md`

## Grenzen

Keine Historie umschreiben (abgeschlossene und blockierte Fälle bleiben, wie sie
sind). Freigabe durch eine Person.
