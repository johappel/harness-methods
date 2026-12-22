---
type: pflege-analyse
id: 2026-12-22-ralph-grenze-mit-pflege-verbinden
status: vorschlag
analysiert: 2026-12-22
auftrag: "../../anfragen/2026-12-22-ralph-grenze-mit-pflege-verbinden.md"
---
# Pflegeanalyse: Ralph-Grenze mit Pflege verbinden

## 1. Einordnung

Änderung an bestehendem Bestand, keine Neuaufnahme. Die Ralph-Schleife ist bereits
in [08 Ausführbare Prüfungen](../../../concepts/08_ausfuehrbare-pruefungen.md) als Absatz
enthalten, mit Guards und dem Hinweis auf die Grenze des Urhebers. Das Konzept
[12 Pflege als Reparatur](../../../concepts/12_pflege-durch-reparatur.md) behandelt
genau den Fall „bestehender Code“, nennt Ralph aber nicht. Die Verbindung fehlt
also auf beiden Seiten und im Beziehungsregister. Es entsteht kein neues Konzept,
weil die Spannung zu einer bestehenden Notiz gehört.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

- `08_ausfuehrbare-pruefungen` verlinkt die Claims `ralph-mechanik` und
  `ralph-grenze-bestandscode` sowie die Quellen `huntley-ralph` und `thoughtworks-ralph`.
  Die Verbindung zu 12 fehlt; Navigation läuft bisher nur über die Belegliste.
- `12_pflege-durch-reparatur` verlinkt 04, 05, 06, 08, 13 und die Claims
  `agentische-wartung` und `harness-einzelfall`. Kein Link zu einem Ralph-Claim.
- Nach der Änderung entstünden zwei neue Kanten (08 → 12, 12 → 08). Beide sind
  Navigation und zugleich Beleg für die Spannung; mehr Kanten sind nicht nötig.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Betroffene Zeilen in `beziehungen.md`:

- `ausfuehrbare-pruefungen | baut_auf | deterministische-leitplanken`
- `pflege-durch-reparatur | baut_auf | ausfuehrbare-pruefungen`
- `pflege-durch-reparatur | baut_auf | architektur-invarianten`
- `graph-orchestrierung | baut_auf | ausfuehrbare-pruefungen`

Gegenrichtung geprüft: 12 baut auf 08 auf, weil gezielte Reparatur Regressionstests
braucht. Die Ralph-Grenze ist dagegen eine Spannung: Eine Schleife mit festem
Auftrag liefert schnell Ergebnisse, aber der Urheber rät bei bestehendem Code
ausdrücklich ab, und Tests bilden gewünschtes Verhalten nur teilweise ab (so 12,
„Wo es endet“). Eine Beziehung `baut_auf` oder `bedacht_in` träfe das nicht; daher
Typ `spannt`.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `concepts/08_ausfuehrbare-pruefungen.md` | ändern | Im Absatz „Ralph-Schleife“ einen Satz ergänzen: Für Pflege an bestehendem Code gilt die Grenze des Urhebers; Verweis auf 12. In „Belege und Verbindungen“ Link auf `12_pflege-durch-reparatur.md` ergänzen. |
| `concepts/12_pflege-durch-reparatur.md` | ändern | In „Wo es endet“ einen Absatz ergänzen: Eine Dauerschleife mit festem Auftrag auf bestehendem Code ist laut Urheber nicht vorgesehen; Verweis auf 08 und auf `claims/ralph-grenze-bestandscode.md`. In „Belege und Verbindungen“ den Claim-Link ergänzen. Frontmatter `aktualisiert` auf 2026-12-22 setzen. |
| `_meta/beziehungen.md` | ändern | Eine neue Zeile in die Tabelle (Typ `spannt`, siehe Abschnitt 5). |

Nicht geändert: keine neue Quelle, kein neuer Claim, keine neue Konzeptnummer,
keine Änderung an `quellen:` im Frontmatter von 12 (siehe offene Frage 1).
Generierte Dateien (`graph.jsonl`, `viz.html`, `beziehungen.html`, `log.md`
usw.) werden in Stufe 02 nur über die Generatoren neu gebaut.

## 5. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `ausfuehrbare-pruefungen` | spannt | `pflege-durch-reparatur` | Eine Schleife mit festem Auftrag und Commit-Gate ist schnell, kann aber auf bestehendem Code Verhalten ändern, das kein Test festhält. Der Urheber rät dafür ab. Abwägung statt einfacher Regel. |

## 6. Nicht ändern / offen

- Offene Frage 1: Der Claim `ralph-grenze-bestandscode` ist in 12 nur verlinkt, nicht
  in dessen `quellen:`-Liste. Ob das zulässig ist, prüft `check.py` in Stufe 02; ich
  habe die Liste bewusst nicht erweitert, bevor die Prüfregel bekannt ist.
- Offene Frage 2: Soll der Satz in 12 die Ralph-Grenze nennen oder nur auf 08 verweisen?
  Vorschlag: nennen, weil 12 ohne den Satz den Fall nicht ausweist.
- Bewusst unverändert: Die Guards (Iterationslimit, Kostenlimit) bleiben als eigener
  Vorschlag markiert. Die Beleglage bleibt „begrenzt“.

## 7. Aufwand und Risiko

Aufwand gering: zwei Absätze und eine Tabellenzeile. Betroffene Leserouten:
„Neu bauen“ und „Pflegen“ (Verweis auf 12 wird dort relevanter). Prüfrisiko:
gering; `check.py` und `entscheidungen.py pruefen` prüfen Links und Typen.
Inhaltliches Risiko: Die Formulierung „Spannung“ könnte als Wertung gelesen
werden; der Text bleibt deshalb bei der Aussage des Urhebers.

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-22-ralph-grenze-mit-pflege-verbinden.md`. Die Analyse
ist die angebotene Fassung; ihre Freigabe wird nicht mehr in diesem Dokument eingetragen.
