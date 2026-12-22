---
type: claim
id: mcp-schutzmassnahmen
titel: "OWASP empfiehlt für MCP: Ausgaben misstrauen, Definitionen festschreiben, isolieren, nicht automatisch freigeben"
status: geprueft
geprueft: 2026-12-22
beleglage: begrenzt
quellen: [owasp-mcp-security]
---
# OWASP empfiehlt für MCP: Ausgaben misstrauen, Definitionen festschreiben, isolieren, nicht automatisch freigeben

## Behauptung

Für MCP-Server gelten eigene Schutzmaßnahmen.

## Beleg

> Treat every tool response as untrusted data, including responses from approved servers.

— [Rohauszug owasp-mcp-security](../sources/raw/owasp-mcp-security.md#untrusted-response)

> Pin tool definitions with cryptographic hashes and verify before each execution.

— [Rohauszug owasp-mcp-security](../sources/raw/owasp-mcp-security.md#pin)

> Sandbox local MCP servers in containers or restricted environments.

— [Rohauszug owasp-mcp-security](../sources/raw/owasp-mcp-security.md#sandbox)

> Never auto-approve tool calls, especially in multi-server setups.

— [Rohauszug owasp-mcp-security](../sources/raw/owasp-mcp-security.md#approval)

## Prüfung

Am 2026-12-22 gegen den Rohauszug geprüft. Die Zitate belegen die Aussage als Position der Quelle, nicht ihre Wirksamkeit.

## Sichere Formulierung

OWASP empfiehlt diese vier Maßnahmen für die Nutzung von MCP.

## Grenzen

Ein Hash erkennt geänderte Definitionen, nicht geänderte Serverlogik (eigene Einordnung).
