# Landkarte – KI-gestützte Softwareentwicklung

Ein ICM-Knowledge-Bundle für Menschen und Agenten, die Software mit KI neu bauen
oder pflegen wollen. Die Leitfrage ist nicht „Welches Tool?“, sondern: Welche
Denk- und Arbeitsweisen halten KI-generierten Code nützlich, prüfbar und wartbar?
Der rote Faden: **KI verstärkt das vorhandene Engineering-System.** Menschen geben
die Richtung vor, das Repository trägt das Gedächtnis, Prüfungen liefern die Fakten.

## Aufbau

- [sources/](sources/CONTEXT.md): Quellennotizen und wörtliche Rohauszüge.
- [claims/](claims/CONTEXT.md): eine geprüfte Außenaussage pro Notiz.
- [concepts/](concepts/CONTEXT.md): Konzepte in vier Clustern; die
  [Konzeptübersicht](concepts/_index.md) ist der Katalog.
- [_meta/viz.html](_meta/viz.html): **ICM-Strukturgraph** – aus Markdown-Links
  und Frontmatter erzeugt; Daten in [_meta/graph.jsonl](_meta/graph.jsonl).
- [_meta/beziehungen.md](_meta/beziehungen.md): **kuratierte Sinnebene** –
  typisierte, begründete Beziehungen; [interaktive Visualisierung](_meta/beziehungen.html).
- [_meta/schema.md](_meta/schema.md): Felder, Status, Evidenzstufen und Regeln.
- [_meta/entscheidungen.md](_meta/entscheidungen.md): **erzeugte Ansicht** der
  offenen menschlichen Entscheidungen mit Links auf Entscheidungsblätter und Prüfstand.
- [_templates/](_templates): Vorlagen; [_tools/](_tools): Indexbau, Linkgraph,
  Visualisierung und Prüfung.
- [pflege/](pflege/CONTEXT.md): zweistufige agentische Pflege-Pipeline für
  semantische Änderungen am Bestand; [log.md](log.md) protokolliert Abschlüsse.

## Wie ich lese

1. Diese Karte und eine Route unten wählen.
2. Die ersten zwei bis vier verlinkten Konzepte lesen; bei Bedarf weiterfolgen.
3. Für Navigation und Verflechtung den [ICM-Viewer](_meta/viz.html) öffnen:
   Er zeigt den aus Markdown-Links erzeugten Strukturgraph. Mit dem Schalter
   „Neighborhood focus“ werden nur der ausgewählte Knoten, seine direkten
   Nachbarn und die Kanten zwischen ihnen hervorgehoben.
4. Für bewertete Abhängigkeiten und Querschnittsanliegen den [Sinn-Graphen](_meta/beziehungen.html)
   öffnen: Er unterscheidet „baut auf“, „wird bedacht in“, „verstärkt“ und
   „steht in Spannung mit“ – kuratiert, nicht automatisch abgeleitet.
5. Für jede Zahl und jede Außenaussage den verlinkten Claim öffnen. Dort stehen
   Beleg, Prüfung, sichere Formulierung und Grenzen.
6. Den Rohauszug nur öffnen, wenn der genaue Wortlaut gebraucht wird.

Nicht der ganze Workspace muss in einen Kontext: Eine Route plus ihre Konzepte
bleibt deutlich unter 8.000 Tokens. Quellen sind absichtlich keine Pflichtlektüre.

## Routen

### Route „Neu bauen“
[01 Produktabsicht](concepts/01_produktabsicht.md) →
[02 Spec-first](concepts/02_spec-first.md) →
[03 Kontext-Kuratierung](concepts/03_kontext-kuratierung.md) →
[04 Repository](concepts/04_repo-als-gedaechtnis.md) →
[05 Kleine Batches](concepts/05_kleine-batches.md) →
[06 Architektur-Invarianten](concepts/06_architektur-invarianten.md) →
[07 Autonomiestufen](concepts/07_autonomiestufen.md) →
[08 Ausführbare Prüfungen](concepts/08_ausfuehrbare-pruefungen.md). Vor der
Umsetzung zusätzlich [10 Sicherheit](concepts/10_sicherheit-als-pflichtpruefung.md)
lesen, vor jedem Agentenlauf [09 Leitplanken](concepts/09_deterministische-leitplanken.md).
Sollen mehrere Agenten arbeitsteilig arbeiten, zusätzlich
[15 Agenten-Schwärme](concepts/15_agenten-schwaerme.md) lesen.

### Route „Pflegen“
[12 Pflege](concepts/12_pflege-durch-reparatur.md) →
[04 Repository](concepts/04_repo-als-gedaechtnis.md) →
[03 Kontext](concepts/03_kontext-kuratierung.md) →
[08 Prüfungen](concepts/08_ausfuehrbare-pruefungen.md) →
[06 Architektur](concepts/06_architektur-invarianten.md) →
[05 Batches](concepts/05_kleine-batches.md) →
[11 Verantwortung](concepts/11_menschliche-verantwortung.md) →
[13 Wirkung](concepts/13_wirkung-statt-output.md).

Vor Änderungen am Agenten-Setup zusätzlich
[21 Agenten-Evals](concepts/21_agenten-evals.md).

### Route „Team einführen“
[13 Wirkung](concepts/13_wirkung-statt-output.md) →
[05 Batches](concepts/05_kleine-batches.md) →
[09 Leitplanken](concepts/09_deterministische-leitplanken.md) →
[07 Autonomiestufen](concepts/07_autonomiestufen.md) →
[11 Verantwortung](concepts/11_menschliche-verantwortung.md) →
[04 Repository](concepts/04_repo-als-gedaechtnis.md).
Für arbeitsteilige Agentenläufe ergänzend
[15 Agenten-Schwärme](concepts/15_agenten-schwaerme.md) und
[19 Agenten-Teams und Übergaben](concepts/19_agenten-teams.md).
Für den Aufbau eines dateibasierten Agenten-Arbeitsbereichs ergänzend
[16 Interpretable Context Methodology (ICM)](concepts/16_interpretable-context-methodology.md)
lesen.
Für ein dauerhaft vom LLM gepflegtes Wissenswiki ergänzend
[17 LLM-Wiki](concepts/17_llm-wiki.md) lesen.
Für wiederkehrende Fähigkeiten ohne festen Ablauf ergänzend
[18 Skills-as-Folders](concepts/18_skills-as-folders.md) lesen.
Für Termine, Mails und andere Organisationsvorgänge ergänzend
[22 Konnektoren und Rechte](concepts/22_konnektoren-und-rechte.md) und
[23 Datenklassen](concepts/23_datenklassen.md) lesen.

Vor Änderungen an Modell, Regeln oder Skills zusätzlich
[21 Agenten-Evals](concepts/21_agenten-evals.md) lesen.

### Route „Risiken prüfen“
[09 Leitplanken](concepts/09_deterministische-leitplanken.md) →
[10 Sicherheit](concepts/10_sicherheit-als-pflichtpruefung.md) →
[11 Verantwortung](concepts/11_menschliche-verantwortung.md) →
[08 Prüfungen](concepts/08_ausfuehrbare-pruefungen.md) →
[13 Wirkung](concepts/13_wirkung-statt-output.md).
Liest der Agent fremde Inhalte oder nutzt MCP, zusätzlich
[20 Prompt Injection](concepts/20_prompt-injection.md).
Hat der Agent Zugriff auf Systeme oder Daten der Organisation, zusätzlich
[22 Konnektoren und Rechte](concepts/22_konnektoren-und-rechte.md) und
[23 Datenklassen](concepts/23_datenklassen.md).

## Was hier bewusst fehlt

- Keine Tool-Rangliste und keine Modell-Empfehlung: Die Konzepte sind
  herstellerneutral formuliert; wo Quellen herstellernah sind, steht das dort.
- Keine fertige Einführungs-Pipeline: Dies ist ein Wissensprodukt, kein
  wiederkehrender Produktionsprozess.
- Keine Scheinsicherheit: Die Beleglage ist pro Notiz ausgewiesen. Wo Evidenz
  dünn ist, steht das ausdrücklich in „Wo es endet“.
- Kein automatischer Wahrheitsanspruch: Der Linkgraph zeigt, was verlinkt ist,
  nicht was inhaltlich gilt. Die typisierte Sinnebene ist redaktionell.

## Prüfung und Pflege

- **Semantische Pflege:** `python -I _tools/new_pflegefall.py "Kurzer Titel"`,
  dann [01_analyse](pflege/01_analyse/CONTEXT.md), dokumentierte Freigabe im
  Entscheidungsblatt, danach [02_anwenden](pflege/02_anwenden/CONTEXT.md).
- **Kataloge und Sinngraph bauen (zuerst):** `python -I _tools/index.py`
- **ICM-Linkgraph bauen (danach):** `python -I _tools/links.py --skip sources --skip claims --skip _meta --skip pflege --graph _meta/graph.jsonl`
  und danach `python -I _tools/viz.py _meta/graph.jsonl -o _meta/viz.html`.
  Ohne `--skip` entsteht der Gesamtgraph inklusive Quellen und Claims.
- **Pflege-Entscheidungen prüfen:** `python -I _tools/entscheidungen.py pruefen`
  (erzeugt mit `liste` auch `_meta/entscheidungen.md`; `index.py` schreibt sie
  ebenfalls neu)
- **Vollständige Prüfung:** `python -I _tools/check.py` (schreibt `_meta/check.md`)
- Der ICM-Viewer lädt Cytoscape und marked beim Öffnen per CDN; die kuratierte
  Sinnebene und die statische SVG sind offline nutzbar.
- Quellen ändern sich: neue Momentaufnahme anlegen, alte Notiz auf `veraltet`
  setzen, abhängige Claims und Konzepte erneut prüfen.
