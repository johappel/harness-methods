---
type: claim
id: sicherheit-generierter-code
titel: "In Veracodes Benchmark führten 45 Prozent der KI-Codeaufgaben zu Sicherheitslücken der OWASP Top 10"
status: geprueft
geprueft: 2026-12-20
beleglage: begrenzt
quellen: [veracode-2025]
---
# Sicherheit ist im generierten Code kein Nebenprodukt

## Behauptung

In der von Veracode veröffentlichten Benchmark-Studie führte KI-generierter Code
bei 45 Prozent der Aufgaben zu Sicherheitslücken aus der OWASP Top 10. Die
Modelle wurden bei einer Wahl zwischen sicherer und unsicherer Umsetzung in
45 Prozent der Fälle unsicher.

## Beleg

> The study analyzed 80 curated coding tasks across more than 100 large language models (LLMs), revealing that while AI produces functional code, it introduces security vulnerabilities in 45 percent of cases.

— [Rohauszug Veracode 2025](../sources/raw/veracode-2025.md#study)

> In 45 percent of all test cases, LLMs introduced vulnerabilities classified within the OWASP (Open Web Application Security Project) Top 10—the most critical web application security risks.

— [Rohauszug Veracode 2025](../sources/raw/veracode-2025.md#owasp)

> The research demonstrates a troubling pattern: when given a choice between a secure and insecure method to write code, GenAI models chose the insecure option 45 percent of the time.

— [Rohauszug Veracode 2025](../sources/raw/veracode-2025.md#insecure-choice)

## Prüfung

Am 2026-12-20 gegen die Pressemitteilung und den Rohauszug geprüft. Die drei
Zitate beziehen sich auf dieselbe Studie aus 80 kuratierten Aufgaben und mehr
als 100 Modellen. Die Formulierung „45 Prozent der Aufgaben“ ist korrekt; die
Aussage ist auf dieses Benchmark begrenzt.

## Sichere Formulierung

„In einer von Veracode veröffentlichten Benchmark-Studie mit 80 kuratierten
Aufgaben und mehr als 100 Sprachmodellen führte generierter Code in 45 Prozent
der Fälle zu Sicherheitslücken der OWASP Top 10. Das ist kein allgemeiner
Prozentsatz für reale Projekte.“

## Grenzen

Anbieterstudie eines Sicherheitsunternehmens, kein unabhängiges Gutachten. Die
Aufgaben sind kuratiert und auf Codevervollständigung zugeschnitten, nicht auf
reale Agenten-Workflows oder eure Codebasis. Die vollständige Methodik und die
Schwere der Funde wurden hier nicht geprüft. Der Befund begründet Wachsamkeit,
nicht eine pauschale Quote.
