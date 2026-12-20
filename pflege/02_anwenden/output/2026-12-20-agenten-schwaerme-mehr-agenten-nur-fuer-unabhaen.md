---
type: pflege-ergebnis
id: 2026-12-20-agenten-schwaerme-mehr-agenten-nur-fuer-unabhaen
status: umgesetzt
abgeschlossen: 2026-12-20
analyse: "../../01_analyse/output/2026-12-20-agenten-schwaerme-mehr-agenten-nur-fuer-unabhaen.md"
---
# Pflegeergebnis: Agenten-Schwärme – Mehr Agenten nur für unabhängige Arbeit

## Umsetzung

Das freigegebene Delta wurde umgesetzt: neue Quelle mit Rohauszug, Quellennotiz,
acht Claims, Konzept `15_agenten-schwaerme.md`, fünf Beziehungszeilen,
Navigationsverweise in `CONTEXT.md`, in Konzept 03 und in Konzept 14 sowie
neu gebaute Kataloge und Visualisierungen. Die Freigabe durch den getrennten
Prüf-Agenten `pruefer` vom 2026-12-20 lag vor der Umsetzung vor.

Die beiden Auflagen aus der Freigabe wurden so erfüllt:

1. **Zahl 90,2 % mit zuständigem Claim:** Statt die Zahl zu streichen, wurde
   der zusätzliche Claim `claims/schwarm-eval.md` aufgenommen und das Konzept
   verweist für die Zahl auf ihn. Damit sind es acht neue Claims.
2. **Engere Bindung an den Wortlaut:** `schwarm-aufwand` nennt „10-15 Aufrufe
   je Subagent“; `schwarm-synchronitaet` ist ausdrücklich auf den Stand zum
   Zeitpunkt des Beitrags bezogen; `schwarm-grenzen` trennt gemeinsamen
   Kontext/viele Abhängigkeiten von Coding als Beispiel für geringere
   Parallelisierbarkeit. Die Aussagen sind als Anthropics Praxis in seinem
   Research-System attribuiert.

## Geänderte Dateien

- `sources/raw/anthropic-multiagent.md` – neu: wörtlicher Rohauszug mit elf Ankern.
- `sources/anthropic-multiagent.md` – neu: Quellennotiz.
- `claims/orchestrator-worker.md` – neu.
- `claims/schwarm-grenzen.md` – neu.
- `claims/schwarm-kosten.md` – neu.
- `claims/delegationsauftrag.md` – neu.
- `claims/schwarm-aufwand.md` – neu.
- `claims/artefakt-uebergabe.md` – neu.
- `claims/schwarm-synchronitaet.md` – neu.
- `claims/schwarm-eval.md` – neu (Auflage 1).
- `concepts/15_agenten-schwaerme.md` – neu.
- `_meta/beziehungen.md` – fünf Zeilen angehängt, bestehende unverändert.
- `CONTEXT.md` – Konzeptzahl auf 15, Beziehungszahl auf 43 aktualisiert; je
  ein Routenverweis in „Neu bauen“ und „Team einführen“ (Beziehungszahl als
  Nachtrag, siehe Nachkontrolle).
- `concepts/03_kontext-kuratierung.md` – Link auf 15 in „Verwandte Konzepte“.
- `concepts/14_graph-orchestrierung.md` – Link auf 15 in „Belege und Verbindungen“.
- `_tools/index.py` – Nachtrag: `agenten-schwaerme` in `NODE_LABELS` und
  `NODE_CENTERS` ergänzt (siehe Abweichungen).
- `_meta/graph.jsonl`, `_meta/viz.html`, `concepts/_index.md`,
  `sources/_index.md`, `claims/_index.md`, `_meta/beziehungen.html`,
  `_meta/beziehungen.svg`, `_meta/check.md` – mit den Werkzeugen neu gebaut.
- `_meta/beziehungen-vorschau.png` und `_meta/viz-vorschau.png` – Nachtrag:
  aus den neu gebauten HTML-Dateien per Headless-Browser neu erzeugt (siehe
  Nachkontrolle).
- `log.md` – Eintrag zu diesem Pflegefall ergänzt.
- `pflege/anfragen/2026-12-20-agenten-schwaerme-mehr-agenten-nur-fuer-unabhaen.md`,
  `pflege/01_analyse/output/2026-12-20-agenten-schwaerme-mehr-agenten-nur-fuer-unabhaen.md`,
  `pflege/02_anwenden/output/2026-12-20-agenten-schwaerme-mehr-agenten-nur-fuer-unabhaen.md`
  – Pflegefall, Analyse mit Freigabe, dieses Ergebnis.

## Ausgeführte Prüfungen

- `python -I _tools/links.py --skip sources --skip claims --skip _meta --skip pflege --graph _meta/graph.jsonl` – 23 files, 285 links and inputs checked, 0 broken.
- `python -I _tools/viz.py _meta/graph.jsonl -o _meta/viz.html` – wrote viz.html: 15 nodes, 68 edges.
- `python -I _tools/index.py` – `sources/_index.md`, `claims/_index.md`, `concepts/_index.md`, `_meta/beziehungen.svg`, `_meta/beziehungen.html` geschrieben.
- `python -I _tools/check.py` – **PASS**: 44 veröffentlichte Notizen, 40 Blockzitate, 43 typisierte Beziehungen, 15 Konzeptknoten im Linkgraphen, 0 Fehler. Der Bericht `_meta/check.md` beginnt mit `pass`.

## Nachkontrolle

- **Erste Nachkontrolle (2026-12-20, Prüf-Agent `pruefer`): FAIL.** Die
  inhaltlichen Auflagen sind erfüllt; zwei Altstände blieben: `CONTEXT.md`
  nannte 38 statt 43 Beziehungen, und `_meta/beziehungen-vorschau.png` zeigte
  noch 14 Konzepte/38 Beziehungen. Zusätzlich gestellt: Auch
  `_meta/viz-vorschau.png` zeigte den Graphen mit 14 statt 15 Knoten. Der
  Status war bis zur Behebung `blockiert`.
- **Dritter Nachtrag (von `pruefer` freigegeben):** genau diese drei Punkte:
  `CONTEXT.md` Zeile 17 auf 43 Beziehungen; beide Vorschaubilder aus den
  aktuellen HTML-Dateien per Headless-Browser vollständig neu erzeugen,
  bisherige Bildgrößen beibehalten und visuell prüfen; Nachtrag dokumentieren.
- **Behebung (2026-12-20):** `CONTEXT.md` auf „43 typisierte, begründete
  Beziehungen“ korrigiert. `_meta/beziehungen-vorschau.png` (1600×1140) und
  `_meta/viz-vorschau.png` (1600×1000) mit Chrome headless aus den aktuell
  neu gebauten `_meta/beziehungen.html` bzw. `_meta/viz.html` erzeugt. Visuell
  geprüft: Beziehungsvorschau zeigt „15 Konzepte, 43 typisierte Beziehungen“
  und den Knoten 15; Strukturgraph zeigt „15 Agenten-Schwärme“. `check.py`
  danach erneut: PASS (Zählungen unverändert).
- **Abschließende Nachkontrolle (2026-12-20, Prüf-Agent `pruefer`): PASS.**
  `CONTEXT.md` nennt korrekt 43 Beziehungen; beide Vorschaubilder sind aktuell
  und zeigen den neuen Knoten; `_meta/check.md` beginnt mit `pass` (44
  Notizen, 40 Blockzitate, 43 Beziehungen, 15 Konzeptknoten, 0 Fehler). Seit
  dem Nachtrag wurden nur die drei freigegebenen Dateien sowie Ergebnis- und
  Prüfbericht geändert; `_tools/index.py` enthält weiterhin nur die zwei
  vereinbarten Einträge. Der Status durfte auf `umgesetzt` gesetzt werden.

## Abweichungen und offene Punkte

- **Auflagen aus der Freigabe** (keine inhaltliche Abweichung, aber gegenüber
  dem Entwurf): ein achter Claim `schwarm-eval` statt sieben; die unter
  „Umsetzung“ genannten Wortlautpräzisierungen.
- **Technischer Nachtrag, vom Prüf-Agenten freigegeben:** `_tools/index.py`
  brach beim Neubau mit `KeyError: 'agenten-schwaerme'` ab, weil die
  Beziehungsvisualisierung feste Knotenpositionen führt. Auf Rückfrage hat
  `pruefer` am 2026-12-20 ausschließlich diese zwei Einträge als notwendige
  Folge freigegeben: `"agenten-schwaerme": ["Agenten-", "Schwärme"]` in
  `NODE_LABELS` und `"agenten-schwaerme": (590, 380)` in `NODE_CENTERS`.
  Keine weitere Logik- oder Layoutänderung. `python -I _tools/index.py` und
  `check.py` liefen danach erfolgreich.
- **Weiterer Nachtrag, vom Prüf-Agenten freigegeben:** Korrektur der
  verbliebenen Altstände in `CONTEXT.md` und den beiden Vorschaubildern; siehe
  Nachkontrolle. Keine inhaltliche Änderung an Konzept, Claims oder Register.
- **Offene Punkte:** keine im Umfang des Deltas; die abschließende Nachkontrolle
  durch `pruefer` endete mit PASS. Unabhängige Studien zur Übertragbarkeit auf
  Softwareentwicklung bleiben eine Lücke; die konkrete Harness-Anwendung
  (Subagenten, Workflows, Team-Aufgabenboard) ist nicht Teil dieser
  quellenkundlichen Konzeptnotiz und wird separat in der Antwort skizziert.
