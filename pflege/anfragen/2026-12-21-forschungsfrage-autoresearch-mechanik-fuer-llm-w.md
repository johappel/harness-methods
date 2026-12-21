---
type: pflege-auftrag
id: 2026-12-21-forschungsfrage-autoresearch-mechanik-fuer-llm-w
titel: "Forschungsfrage: Autoresearch-Mechanik für LLM-Wiki"
status: eingegangen
erstellt: 2026-12-21
ausloeser: "Nutzerfrage nach dem Pilotabgleich zu LLM-Wiki: Ist karpathy/autoresearch die Mechanik, die ein LLM-Wiki selbständig und qualitativ verbessernd betreibt? Kritikpunkt: Der Lint-Schritt im Idea File prüft das Wiki durch dasselbe LLM, das es erzeugt hat, ohne unabhängiges messbares Signal."
betroffen: [ausfuehrbare-pruefungen]
---
# Pflegeauftrag: Forschungsfrage: Autoresearch-Mechanik für LLM-Wiki

## Auslöser und Beobachtung

Im Gespräch zur offenen Entscheidung [LLM-Wiki als Konzept aufnehmen](../entscheidungen/2026-12-20-llm-wiki-als-konzept-aufnehmen.md) wurde die Frage gestellt, ob
[karpathy/autoresearch](https://github.com/karpathy/autoresearch) die Mechanik ist, die einem LLM-Wiki Selbständigkeit gibt und seine Qualität fortlaufend verbessert.

Belegt ist bislang:
- Das Idea File [llm-wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) beschreibt Ingest, Query und Lint. Lint lässt das LLM das Wiki regelmäßig auf Widersprüche, veraltete Aussagen und Lücken prüfen ([Pilot-Abgleich, Abschnitt Abläufe](../../_pilot/Auftraege/20261220-llm-wiki-abgleich/02_bearbeiten/output/llm-wiki-abgleich.md)).
- Autoresearch wird im Idea File nach dem bisher geprüften Stand nicht erwähnt.
- Autoresearch optimiert nach Suchergebnissen einen festen, messbaren Wert in einer Trainingsschleife. Die Details sind nicht am Repo selbst geprüft.

Nicht belegt ist, dass Karpathy beide Ansätze verbindet oder dass ein so gekoppeltes Wiki die Qualität tatsächlich verbessert.

## Gewünschte Wirkung

Prüfen, ob und wie ein LLM-Wiki einen unabhängigen, messbaren Prüfschritt braucht, um Qualität über Selbstkontrolle hinaus abzusichern. Die Analyse soll klären:
- Welche Mechanik aus autoresearch (fester Messwert, Behalten nur bei Verbesserung) auf Wissensnotizen übertragbar ist und was nicht.
- Ob das Bundle dafür Prüfungen nach [Konzept 08](../../concepts/08_ausfuehrbare-pruefungen.md) braucht und welche.
- Ob autoresearch als eigene Quelle aufzunehmen ist.

Ausdrücklich nicht: die Verbindung zwischen Karpathys beiden Projekten als Tatsache darstellen, den Nutzen von LLM-Wiki oder autoresearch als belegt ausweisen oder die offene Entscheidung zum Konzept 17 vorwegnehmen.

## Bekannte betroffene Dateien

- `sources/` (autoresearch, nur falls als Quelle aufgenommen)
- `concepts/08_ausfuehrbare-pruefungen.md` (nur falls die Frage dort eine Lücke belegt)

## Grenzen

Die Analyse liest das autoresearch-Repo selbst, bevor sie irgendetwas als Befund festhält. Freigabe nur durch einen Menschen oder einen getrennt benannten Prüf-Agenten; der analysierende Agent gibt nicht selbst frei.
