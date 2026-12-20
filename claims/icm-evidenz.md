---
type: claim
id: icm-evidenz
titel: "Die Autoren von ICM berichten selbstberichtete Praktikererfahrungen aus einer selbstgewählten Community und Tests mit einer Modellfamilie; eine kontrollierte Vergleichsstudie liegt nicht vor"
status: geprueft
geprueft: 2026-12-20
beleglage: begrenzt
quellen: [icm-paper]
---
# Für ICM liegen keine kontrollierten Vergleichsdaten vor

## Behauptung

Die Autoren berichten für ICM selbstberichtete Praktikererfahrungen aus einer
selbstgewählten Community und Tests mit einer einzigen Modellfamilie. Eine
kontrollierte Vergleichsstudie zwischen geschichtetem Kontext und einem
monolithischen Prompt-Ansatz liegt nicht vor.

## Beleg

> Several limitations constrain the conclusions that can be drawn from the current work, and naming them is important for interpreting the results above. The practitioner community provides a broader evidence base than single-author observation, but data collection has been informal: observations come from ongoing conversations rather than structured interviews, diary studies, or instrumented usage logging. The community is invite-only and self-selected, introducing both selection bias and potential enthusiasm bias. The reported intervention patterns (30 of 33 practitioners observing a U-shape) are self-reported through conversation and have not been verified through controlled measurement.

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#evidenz)

> While ICM has been adopted across content production, academic research, and policy analysis workflows, the majority of active use remains concentrated in content production. The academic and policy deployments are early-stage, and their outcomes cannot yet be reported in detail. All testing was conducted using a single model family (Claude Opus 4.6 and Sonnet 4.6). Cross-model evaluation is a natural next step but falls outside the scope of this paper, which focuses on the architectural pattern and its interaction properties rather than model-specific performance. Output quality may vary with other models, particularly those with different context-handling characteristics.

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#evidenz)

> No controlled comparison has been conducted between ICM’s staged context loading and a monolithic prompting approach on the same tasks, so the claim that scoped context improves output quality rests on the theoretical support from the “lost in the middle” literature and practitioner judgment rather than measured effect sizes. A formal user study with systematic data collection, structured interviews, and controlled comparisons across varied workflow types and participant backgrounds would substantially strengthen the empirical foundations of this work.

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#evidenz)

## Prüfung

Am 2026-12-20 gegen den Rohauszug der HTML-Fassung v2 geprüft. Der Abschnitt
„Threats to Validity“ nennt die informelle Datenerhebung, die selbstgewählte
invite-only-Community, die selbstberichteten Interventionsmuster, die einzelne
Modellfamilie und das Fehlen einer kontrollierten Vergleichsstudie. Die
Einschränkungen stammen von den Autoren selbst.

## Sichere Formulierung

„Die Autoren von ICM räumen ein, dass ihre Evidenz begrenzt ist: Die
Praktikerbeobachtungen sind selbstberichtet und stammen aus einer
selbstgewählten Community; die Tests nutzten eine einzige Modellfamilie, und
eine kontrollierte Vergleichsstudie der geschichteten Kontextladung gegenüber
einem monolithischen Prompt-Ansatz fehlt.“

## Grenzen

Die Aussage beruht auf der Selbstauskunft der Autoren in einem Preprint. Sie
ist kein unabhängiger Review, keine Replikation und keine Messung der
Ausgabequalität. Die berichteten 30 von 33 Praktikern sind eine
Gelegenheitsstichprobe aus einem invite-only-Umfeld, keine repräsentative
Erhebung.
