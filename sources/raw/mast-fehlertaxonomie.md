# Rohauszug – MAST (Why Do Multi-Agent LLM Systems Fail?)

- Original: https://arxiv.org/html/2503.13657v3 (Abstract: https://arxiv.org/abs/2503.13657)
- Abgerufen: 2026-12-21
- Art: gekürzter, wörtlicher Auszug; kein vollständiger Seitenspiegel
- Schreibweise: Hervorhebungen und Links entfernt. Der Kappa-Wert liegt in der HTML-Fassung als LaTeX-Markup vor (κ\=0.88); hier in der gerenderten Form κ=0.88 wiedergegeben. Sonst Wortlaut und Zeichensetzung beibehalten. Die Passagen wurden am 2026-12-21 gegen den Volltext geprüft.

## kategorien

> identifies 14 fine-grained failure modes

> organized into 3 overarching categories

Hinweis: Diese beiden Sätze stammen aus Abschnitt 4 (Einleitung). Die Kategorienamen „FC1. System Design Issues“ und „FC2. Inter-Agent Misalignment“ stehen wörtlich im Abschnitt 4; die Zählungen je Kategorie und die Modusnamen stehen nicht wörtlich im Rohauszug (nur in Anhang A, nicht zeichengenau geprüft).

## kappa-abstract

> validated by high inter-annotator agreement (κ=0.88)

## kappa

> We measure agreement using Cohen’s Kappa score, achieving a strong average of κ=0.88 in the final rounds.

## systemdesign

> MAS failure is not merely a function of challenges in the underlying model; a well-designed MAS can result in performance gain when using the same underlying model.

## llm-grenzen

> We acknowledge that some MAS failures can stem from fundamental limitations of current LLMs

## model-allein

> we conjecture that improvements in the base model capabilities will be insufficient to address the full MAST.

## organisation

> many MAS failures arise from the challenges in organizational design and agent coordination rather than the limitations of individual agents

## anhang-a-v1

- Original: https://arxiv.org/html/2503.13657v1 (arXiv:2503.13657v1 [cs.AI], 17 Mar 2025). Dieser Abschnitt stammt aus Version v1, nicht aus v3.
- Abgerufen: 2026-12-21; am selben Tag gegen den Volltext von Anhang A der Fassung v1 geprüft (unabhängiger Prüflauf).
- Anhang A der Fassung v1 trägt den Titel „Appendix A MASFT Failure Categories: Deep Dive“. Die Überschriften der Unterabschnitte lauten:
  - A.1 FC1. Specification and System Design Failures
  - A.2 FC2. Inter-Agent Misalignment
  - A.3 FC3. Task Verification and Termination

Die drei Zählsätze, je am Anfang des Unterabschnitts:

> We identify five failure modes under this category:

> We identify six failure modes under this category:

> We identify three failure modes under this category:
