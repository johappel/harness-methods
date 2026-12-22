---
type: pflege-ergebnis
id: 2026-12-21-quellenaufnahme-agenten-teams
status: blockiert
abgeschlossen: 2026-12-21
analyse: "../../01_analyse/output/2026-12-21-quellenaufnahme-agenten-teams.md"
---
# Pflegeergebnis: Quellenaufnahme Agenten-Teams

## Umsetzung

Freigegeben als Revision 1 durch Joachim am 2026-12-21. Umgesetzt wurden vier
Quellen mit Rohauszug und Quellennotiz sowie sechs Claims. Vor der Umsetzung wurden
die wörtlichen Passagen gegen die Volltexte geprüft; dabei stellte sich eine
Abweichung heraus.

**Abweichung (Claim `mast-fehlermodi`):** Das Delta sah als Behauptung „MAST beschreibt
14 Fehlermodi in drei Kategorien“ mit den Zählungen 5/6/3 und dem Beleg „Anhang A“ vor.
Anhang A konnte im Prüflauf nicht zeichengenau gelesen werden. Belegt sind dagegen
wörtlich: „identifies 14 fine-grained failure modes“ und „organized into 3 overarching
categories“ (Abschnitt 4). Die Zählungen je Kategorie und die Modusnamen wurden daher
nicht übernommen; der Claim ist auf die belegten Aussagen eingeschränkt. Das ist eine
Abweichung vom freigegebenen Delta, die nach dem Vertrag von Stufe 02 zum Stopp führt.
Die Entscheidung liegt beim Menschen (siehe Rückfrage im Entscheidungsblatt).

Weitere Befunde bei der Prüfung:

- MSEval: Alle sechs geprüften Passagen stehen wörtlich im Volltext. Die Laufzahl bleibt
  widersprüchlich (100 im Abstract, 300 im Ergebnisteil); die Aufsichtsaussage ist nicht
  übernommen.
- MAST: Die Kappa-Sätze stehen im Volltext, allerdings mit LaTeX-Markup in der
  HTML-Fassung; im Rohauszug ist die gerenderte Form κ=0.88 angegeben.
- Claude Code und OpenAI: alle geprüften Passagen wörtlich im Volltext.

## Geänderte Dateien

- `sources/raw/mseval-coordination-mode.md` – neu
- `sources/mseval-coordination-mode.md` – neu
- `sources/raw/mast-fehlertaxonomie.md` – neu
- `sources/mast-fehlertaxonomie.md` – neu
- `sources/raw/claude-code-agent-teams.md` – neu
- `sources/claude-code-agent-teams.md` – neu
- `sources/raw/openai-agents-handoffs.md` – neu
- `sources/openai-agents-handoffs.md` – neu
- `claims/mseval-topologie-streuung.md` – neu
- `claims/mast-fehlermodi.md` – neu, eingeschränkt (siehe Abweichung)
- `claims/mast-systemdesign.md` – neu
- `claims/claude-code-teams-experimentell.md` – neu
- `claims/claude-code-teams-aufwand.md` – neu
- `claims/handoff-verlauf.md` – neu
- `_meta/*`, `sources/_index.md`, `claims/_index.md`, `concepts/_index.md` – neu gebaut
- `pflege/entscheidungen/2026-12-21-quellenaufnahme-agenten-teams.md` – Freigabe, Zustand `in_anwendung`, dann Rückfrage
- `log.md` – Eintrag

## Ausgeführte Prüfungen

- `python -I _tools/links.py --skip ... --graph _meta/graph.jsonl` – 57 Dateien, 435 Verweise, 0 defekt
- `python -I _tools/viz.py _meta/graph.jsonl -o _meta/viz.html` – 36 Knoten, 109 Kanten
- `python -I _tools/index.py` – Kataloge und Entscheidungsübersicht neu gebaut
- `python -I _tools/entscheidungen.py pruefen` – 9 Entscheidungen konsistent
- `python -I _tools/check.py` – pass: 69 Notizen, 77 Blockzitate gegen Rohauszüge, 0 Fehler

## Abweichungen und offene Punkte

- Claim `mast-fehlermodi`: eingeschränkt auf die wörtlich belegten Aussagen (Abweichung vom Delta).
  Offen: Soll der Claim mit den Zählungen je Kategorie erst nach Prüfung von Anhang A
  ergänzt werden, oder genügt die eingeschränkte Fassung?
- Die Nachkontrolle ist noch nicht gelaufen; der Fall bleibt bis zur Entscheidung `blockiert`.
- Nicht übernommen: die Aufsichtsaussage aus MSEval (Widerspruch im Text), die Laufzahl
  (100 vs. 300), ChatDev, CrewAI, AutoGen, A2A.
- Der Vorgänger-Fall `2026-12-21-agenten-teams-und-uebergaben` bleibt mit Revision 1
  offen; seine Lücken-Formulierung ist durch diese Quellen überholt.
