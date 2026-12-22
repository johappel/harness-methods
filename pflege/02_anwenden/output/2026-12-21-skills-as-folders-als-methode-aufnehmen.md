---
type: pflege-ergebnis
id: 2026-12-21-skills-as-folders-als-methode-aufnehmen
status: blockiert
abgeschlossen: 2026-12-21
analyse: "../../01_analyse/output/2026-12-21-skills-as-folders-als-methode-aufnehmen.md"
---
# Pflegeergebnis: Skills-as-Folders als Methode aufnehmen

## Umsetzung

Stufe 02 wurde für Revision 2 (freigegeben von Joachim, 2026-12-21) gestartet.
Vor der ersten Wissensänderung wurde eine Abweichung vom freigegebenen Delta
festgestellt. Deshalb ist nichts im Bestand geändert worden.

**Abweichung:** Das Delta nennt den Claim `skills-zero-boilerplate` als
„Behauptung des eingefügten Texts“. Gleichzeitig nennt es die Quelle dieses
Textes (`sources/skills-as-folders.md`) mit „nicht anlegen“. Ein Claim braucht
nach `_templates/claim.md` und `_meta/schema.md` mindestens eine Quelle im
Frontmatter und einen wörtlichen Beleg aus deren Rohauszug. Ohne eine der beiden
Angaben lässt sich der Claim nicht sauber anlegen. Die Stufe 02 hält deshalb an
und setzt nichts um, bis die Freigabe geklärt ist.

**Vorbereitete, noch nicht geschriebene Stellen** (Originalstellen wurden per
Abrufhilfe am 2026-12-21 gelesen; ein Abgleich mit dem HTML-Quelltext steht aus):

- Spezifikation (`agentskills.io/specification`): Pflichtfelder `name` (max. 64
  Zeichen) und `description` (max. 1024 Zeichen); Verzeichnisstruktur mit
  `SKILL.md`, `scripts/`, `references/`, `assets/`; Ladestufen (progressive
  disclosure). Kein Datum auf der Seite.
- Client-Seite (`agentskills.io/client-implementation/adding-skills-support`):
  `.agents/skills/` als clientübergreifende Konvention; Projektebene überschreibt
  Benutzerebene. Kein Datum auf der Seite.
- Claude-Code-Seite (`code.claude.com/docs/en/skills`): Ladeorte
  `.claude/skills/` (persönlich, Projekt, verschachtelt, `--add-dir`, Plugin).
  `.agents/skills/` wird nicht genannt. Kein Datum auf der Seite; der Abruf
  wurde nach etwa 40.000 von 109.715 Zeichen abgeschnitten.

## Geänderte Dateien

Keine. Die Freigabe ist unverändert in `pflege/entscheidungen/`.

## Ausgeführte Prüfungen

- `python -I _tools/entscheidungen.py pruefen` – siehe Abschlusslauf unten
- `python -I _tools/check.py` – siehe Abschlusslauf unten

## Abweichungen und offene Punkte

Benötigte Entscheidung (Joachim):

1. **Quelle ergänzen:** Der eingefügte Text wird als Sekundärquelle mit
   unbekanntem Urheber angelegt, damit der Claim einen Beleg hat. Dafür braucht
   es eine neue Revision mit geändertem Delta, also eine neue Freigabe.
2. **Claim streichen:** `skills-zero-boilerplate` entfällt. Die übrigen Teile
   des Deltas bleiben, und die Konzeptnotiz 18 erwähnt die Zero-Boilerplate-
   Behauptung nicht.

Bis dahin bleibt der Fall `blockiert`.
