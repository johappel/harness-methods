---
type: source
key: mast-fehlertaxonomie
titel: "Why Do Multi-Agent LLM Systems Fail?"
urheber: "Mert Cemri, Melissa Z. Pan, Shuyi Yang u. a. (UC Berkeley)"
datum: 2025-10
quelle: https://arxiv.org/abs/2503.13657
quelle_typ: preprint
status: geprueft
abgerufen: 2026-12-21
roh: raw/mast-fehlertaxonomie.md
---
# MAST – Fehlertaxonomie für Multi-Agenten-Systeme – Quellennotiz

## Was die Quelle ist

Ein arXiv-Preprint (erste Fassung 2025-03, hier v3 vom 26.10.2025) mit der
Fehlertaxonomie MAST. Die Taxonomie entstand aus annotierten Traces aus fünf
Multi-Agenten-Frameworks und wurde über mehrere Annotationsrunden verfeinert.
Genutzt wird der [Rohauszug](raw/mast-fehlertaxonomie.md).

## Kernaussagen

- MAST umfasst 14 feinkörnige Fehlermodi, gegliedert in drei übergreifende
  Kategorien ([kategorien](raw/mast-fehlertaxonomie.md#kategorien)). Die Zählung je
  Kategorie steht in Anhang A der Fassung v1 (5, 6, 3; [anhang-a-v1](raw/mast-fehlertaxonomie.md#anhang-a-v1)). Die Modusnamen sind hier nicht übernommen.
- Die Übereinstimmung zwischen menschlichen Annotatoren wird mit Cohen’s Kappa
  κ=0,88 in den letzten Runden angegeben
  ([kappa](raw/mast-fehlertaxonomie.md#kappa)).
- Die Autoren führen viele Fehler auf Systemdesign und Agentenkoordination
  zurück, schließen aber grundlegende LLM-Grenzen nicht aus
  ([systemdesign](raw/mast-fehlertaxonomie.md#systemdesign),
  [llm-grenzen](raw/mast-fehlertaxonomie.md#llm-grenzen)).

## Wo sie endet

- Der Kappa-Wert bezieht sich auf die menschlichen Annotationsrunden. Der
  LLM-Annotator, mit dem die Fehler im großen Maßstab bewertet wurden, erreichte
  κ=0,77 gegen menschliche Labels. Beide Werte nicht vermischen.
- Die Autoren erheben keinen Vollständigkeitsanspruch für die Taxonomie.
- Die Zählung je Kategorie stammt aus Anhang A der Fassung v1 und ist für v3 nicht geprüft.
  In v1 trägt der Code FM-3.3 zwei Einträge.
- Die Autoren vermuten, dass Verbesserungen des Basismodells allein nicht
  ausreichen ([model-allein](raw/mast-fehlertaxonomie.md#model-allein)); das ist
  eine Vermutung, keine experimentelle Prüfung.
- Preprint ohne Peer-Review-Nachweis.

## Verwandte Konzepte

- [15 Agenten-Schwärme](../concepts/15_agenten-schwaerme.md)
- [14 Graph-Orchestrierung](../concepts/14_graph-orchestrierung.md)
