---
type: pflege-analyse
id: 2026-12-21-forschungsfrage-autoresearch-mechanik-fuer-llm-w
status: vorschlag
analysiert: 2026-12-21
auftrag: "../../anfragen/2026-12-21-forschungsfrage-autoresearch-mechanik-fuer-llm-w.md"
---
# Pflegeanalyse: Forschungsfrage: Autoresearch-Mechanik für LLM-Wiki

## 1. Einordnung

Neue Quelle und Forschungsfrage, keine Konzeptaufnahme. Die Frage ist, ob
`karpathy/autoresearch` die Mechanik hinter einem selbständig verbessernden
LLM-Wiki ist. Das Repo ist ein eigenständiges Werkzeug; es trägt ein Muster
(festes Messgerät, Verbesserung behalten, Rest verwerfen), kein Wissensmodell.
Deshalb ist es als **Quelle** einzuordnen, nicht als Konzept. Ob daraus ein
eigenes Konzept oder ein Abschnitt in Konzept 08 wird, entscheidet der Bestand
erst nach Prüfung der Lücke.

**Belegstand (geprüft am 2026-12-21):**
- Repo-README und `program.md` von `karpathy/autoresearch` (Branch `master`,
  Abruf 2026-12-21) gelesen. Das README beschreibt einen Agenten, der
  `train.py` ändert, 5 Minuten trainiert, `val_bpb` vergleicht, behält oder
  verwirft und wiederholt. `prepare.py` ist schreibgeschützt und enthält die
  Bewertungsfunktion `evaluate_bpb` als Maßstab. `program.md` wird vom Menschen
  gepflegt und enthält die Anweisung, nach dem Start **nicht** anzuhalten
  („NEVER STOP“).
- Das README erwähnt Wissensbasen, Wiki oder Knowledge nicht (0 Treffer).
- Das Idea File [llm-wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
  (Rohfassung, Abruf 2026-12-21) erwähnt `autoresearch` nicht (0 Treffer). Sein
  Lint-Schritt ist „periodisch“ vom LLM ausgeführt und nennt Widersprüche,
  veraltete Aussagen, verwaiste Seiten und Lücken. Ein Messwert, ein Verwerfen
  oder eine Schleife sind dort nicht beschrieben.

**Ergebnis der Prüfung:** Die Verbindung „autoresearch ist die Mechanik des
LLM-Wiki“ ist in beiden Quellen nicht belegt. Belegt ist nur die Ähnlichkeit
der Muster.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Die Frage berührt Konzept 08 (`concepts/08_ausfuehrbare-pruefungen.md`) direkt
und Konzept 07 (Autonomiestufen) sowie Konzept 11 (menschliche Verantwortung)
über das Spannungsfeld „NEVER STOP“ gegenüber Freigabegates. Der Pflegeauftrag
nennt nur `ausfuehrbare-pruefungen` als betroffen; das bleibt ausreichend. Die
Nachbarschaft von 07 und 11 wird hier als Prüfpunkt gelistet, nicht als Delta.

Laut Auftrag sind keine Knoten im Linkgraphen neu. Navigationsverweise auf
`sources/` oder die Routen ändern sich nur, wenn die Quelle tatsächlich
aufgenommen wird.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Bestehende Zeilen aus `_meta/beziehungen.md`, die die Frage berühren
(geprüft am 2026-12-21, Zeilen 47–86):

| Von | Typ | Nach | Warum (laut Register) |
|---|---|---|---|
| `autonomiestufen` | baut_auf | `ausfuehrbare-pruefungen` | Ein Agent kann nur dort unbeaufsichtigt arbeiten, wo ein belastbares Bestehen/Fehlschlagen-Signal existiert. |
| `ausfuehrbare-pruefungen` | baut_auf | `deterministische-leitplanken` | Verlässliche Gates brauchen Werkzeuge, die Prüfungen unabhängig von der Stimmung des Agenten erzwingen. |
| `ausfuehrbare-pruefungen` | bedacht_in | `interpretable-context-methodology` | Eine Stufenfolge braucht ein belastbares Fertig-Signal; menschliche Sichtprüfung allein trägt nicht alle Abnahmekriterien. |
| `menschliche-verantwortung` | bedacht_in | `ausfuehrbare-pruefungen` | Ob Tests die Absicht treffen und ob Änderungen an ihnen statthaft sind, bleibt menschliches Urteil. |
| `menschliche-verantwortung` | bedacht_in | `autonomiestufen` | Autonomieentscheidungen brauchen einen benannten Eigentümer und menschliche Freigabe für hohe Risiken. |
| `deterministische-leitplanken` | spannt | `autonomiestufen` | Harte Regeln ermöglichen Autonomie, begrenzen sie aber auch. |

**Nicht im Register, aber für die Frage relevant (Einordnung dieser Analyse):**
Das „NEVER STOP“ in `program.md` steht im Gegensatz zu
`menschliche-verantwortung` → `autonomiestufen`. Das Register sagt bereits, dass
Autonomie Freigabe braucht; eine Zeile dafür wäre eine Beziehungsänderung und
wird hier nicht vorgeschlagen.

Die Zeilen werden in diesem Schritt nicht geändert. Sie sind nur Anhaltspunkte.

## 4. Vorgeschlagenes Delta

Vorschlag, geordnet nach Aufwand. Jede Stufe ist einzeln freigebbar. Die
Freigabe betrifft nur die Stufen, die in der Entscheidung ausdrücklich genannt
werden.

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `sources/autoresearch.md` | neu | Quellennotiz nach Vorlage: `quelle: https://github.com/karpathy/autoresearch`, `quelle_typ` Code-Repository, `datum: 2026-03`, `abgerufen: 2026-12-21`. Kernaussagen mit Ankern: festes Zeitbudget, nur `train.py` veränderbar, `val_bpb` als Maßstab, Verwerfen per Git-Reset, „NEVER STOP“. Grenzen: Single-GPU-Trainingsprojekt, keine Aussagen zu Wissensbasen. |
| `sources/raw/autoresearch-readme.md` | neu | Wörtlicher Auszug der Abschnitte „The idea“, „How it works“, „Design choices“ aus dem README (gekürzt, Abrufdatum dazu). |
| `sources/raw/autoresearch-program.md` | neu | Wörtlicher Auszug aus `program.md`: Abschnitte „Experimentation“ und „The experiment loop“ (inkl. „NEVER STOP“). |
| `claims/autoresearch-mechanik.md` | neu | Claim: Autoresearch optimiert einen festen, im Code nicht veränderbaren Messwert in einer Schleife mit Behalten und Verwerfen. Beleg: Quellennotiz plus Rohauszug. `beleglage: belegt` (Repo-Text), keine Leistungsaussage. |
| `claims/autoresearch-kein-llm-wiki-bezug.md` | neu | Claim: Weder das Repo noch das Idea File verknüpfen beide Projekte. Beleg: Null-Treffer-Prüfung am 2026-12-21, beide Rohfassungen. `beleglage: belegt` für die Aussage, dass die Verbindung nicht im Text steht; ausdrücklich keine Aussage über Absicht des Autors. |
| `concepts/08_ausfuehrbare-pruefungen.md` | ändern (nur Abschnitt „Wo es endet“) | Ergänzung: Eine Schleife braucht einen festen Maßstab, den der Agent nicht ändern kann. Ein Wissensbestand hat meist keinen Messwert dieser Art; dort bleibt die Prüfung eine Rückfrage an Menschen oder eine externe Quelle. Verweis auf die beiden neuen Claims. |
| `_meta/beziehungen.md` | nur nach expliziter Freigabe | Keine neue Zeile in dieser Stufe. Eine Zeile `ausfuehrbare-pruefungen` → autoresearch wäre keine Beziehung zwischen Konzepten und wird nicht vorgeschlagen. |

**Nicht Teil des Vorschlags:** Ein eigenes Konzept „Autoresearch“, ein Cluster
oder eine Route, eine Änderung an Konzept 17 (LLM-Wiki) und jede Behauptung,
Karpathy verbinde beide Projekte.

## 5. Beziehungsdelta

Kein neues Beziehungsdelta im Vorschlag. Die Lücke ist eine Ergänzung in
Konzept 08 und wird nicht als typisierte Beziehung im Register festgehalten,
bis ein Mensch entschieden hat, dass sie dort gehört.

Der Vollständigkeit halber: Falls die offene Entscheidung zu LLM-Wiki (Konzept
17) freigegeben wird, wäre eine spätere Zeile `llm-wiki` → `ausfuehrbare-pruefungen`
(spannt oder bedacht_in) zu prüfen. Das ist ausdrücklich nicht Teil dieses
Vorschlags und hängt von jener Entscheidung ab.

## 6. Nicht ändern / offen

- **Nicht ändern:** Konzept 17 (noch nicht freigegeben), Konzept 07 und Konzept 11
  (nur Prüfpunkte, kein Delta), alle Routen, `CONTEXT.md`, `log.md`.
- **Offen, nur ein Mensch oder eine neue Quelle beantwortet:**
  1. Soll die Verbindung zwischen Autoresearch und LLM-Wiki überhaupt als
     Gegenstand des Bundles geführt werden, oder reicht die Feststellung „nicht
     belegt“?
  2. Soll Autoresearch als eigene Quelle aufgenommen werden, auch ohne Bezug zum
     Wiki? Das wäre eine Quelle über ein Muster, das ICM und Konzept 08
     unabhängig berührt.
  3. Soll das Muster „festes Messgerät, Verwerfen per Git“ als eigenes Konzept
     geführt werden? Die Analyse empfiehlt nein; das Muster ist ein Spezialfall
     von Konzept 08.
  4. Bei der Übertragung auf eine Wissensbasis: Welcher Maßstab wäre unabhängig
     vom LLM und ausführbar? Der Vorschlag nennt keinen; das ist eine offene
     Forschungsfrage, keine Empfehlung.
- **Begriffsgrenze:** Der Abgleich bezieht sich auf die beiden Rohfassungen vom
  2026-12-21. Andere Versionen oder Forks von autoresearch sind nicht geprüft.

## 7. Aufwand und Risiko

- **Aufwand:** Quelle, Rohauszüge und zwei Claims sind klein. Die Ergänzung in
  Konzept 08 ist ein Absatz. Gesamt eine Pflegestufe mit wenigen Dateien.
- **Leserouten:** Keine Route ändert sich. Route „Risiken prüfen“ würde
  Konzept 08 nur mit einem Verweis lesen, wenn es im Abschnitt „Wo es endet“ steht.
- **Prüfrisiken:**
  - Die Gefahr, dass ein Repo-Text als Leistungsbeleg gelesen wird. Deshalb
    ausdrücklich keine Wirksamkeits- oder Erfolgsaussage.
  - Die Gefahr, dass „NEVER STOP“ als Empfehlung gelesen wird. Deshalb nur als
    Quellenzitat mit Gegenhinweis auf Konzept 07 und 11.
  - Die Gefahr, dass der Null-Treffer-Befund als Beweis über die Absicht des
    Autors gelesen wird. Deshalb nur als Textbefund formuliert.

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-21-forschungsfrage-autoresearch-mechanik-fuer-llm-w.md`.
Die Analyse ist die angebotene Fassung; ihre Freigabe wird nicht mehr in diesem
Dokument eingetragen.
