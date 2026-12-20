---
type: claim
id: icm-grenzen
titel: "ICM ist für sequenzielle, menschlich geprüfte Workflows gedacht und kein Ersatz für Multi-Agenten-Frameworks bei Echtzeit-Kollaboration, hoher Nebenläufigkeit oder komplexer automatischer Verzweigung"
status: geprueft
geprueft: 2026-12-20
beleglage: begrenzt
quellen: [icm-paper]
---
# ICM ist sequenziell und kein Ersatz für jede Multi-Agenten-Architektur

## Behauptung

ICM ist für sequenzielle, wiederholbare, menschlich geprüfte Workflows gedacht.
Es ist kein Ersatz für Multi-Agenten-Frameworks bei Echtzeit-Kollaboration,
hoher Nebenläufigkeit oder komplexer automatischer Verzweigung.

## Beleg

> ICM is not a replacement for multi-agent frameworks in every context.

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#grenzen)

> Real-time multi-agent collaboration, where agents need to communicate dynamically and respond to each other’s outputs in tight loops, requires the kind of message-passing infrastructure that AutoGen and similar frameworks provide. ICM’s sequential, file-based handoffs are too slow for this.

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#grenzen)

> High-concurrency systems where many users hit the same pipeline simultaneously need proper queueing, state isolation, and deployment infrastructure. ICM is local-first by design. Scaling it to concurrent users would require building the infrastructure ICM was designed to avoid.

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#grenzen)

> Workflows that require complex branching logic based on AI decisions mid-pipeline are awkward in ICM. A human can make branching decisions between stages (run stage 3a instead of 3b based on what they see in the stage 2 output), but automated branching would require scripting that moves ICM toward being a framework itself.

— [Rohauszug icm-paper](../sources/raw/icm-paper.md#grenzen)

## Prüfung

Am 2026-12-20 gegen den Rohauszug der HTML-Fassung v2 geprüft. Der Abschnitt
„Where This Does Not Work“ nennt die drei Grenzen ausdrücklich:
Echtzeit-Mehr-Agenten-Kollaboration, hohe Nebenläufigkeit und komplexe
automatische Verzweigung. Die Aussage gibt die Position der Autoren wieder.

## Sichere Formulierung

„Van Clief und McDermott grenzen ICM auf sequenzielle, wiederholbare,
menschlich geprüfte Workflows ein. Für Echtzeit-Mehr-Agenten-Kollaboration,
hohe Nebenläufigkeit und komplexe automatische Verzweigung sehen sie ICM nicht
als Ersatz für Multi-Agenten-Frameworks oder Runtime-Infrastruktur.“

## Grenzen

Die Abgrenzung ist die Einschätzung der Autoren, nicht das Ergebnis eines
unabhängigen Vergleichs. Sie belegt weder, wo die Grenze im Einzelfall genau
liegt, noch dass ICM innerhalb seines Anwendungsbereichs bessere Ergebnisse
erzielt.
