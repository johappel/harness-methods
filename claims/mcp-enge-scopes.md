---
type: claim
id: mcp-enge-scopes
titel: "MCP verlangt keine Weitergabe fremder Tokens und empfiehlt enge Scopes"
status: geprueft
geprueft: 2026-12-22
beleglage: begrenzt
quellen: [mcp-authorization]
---
# MCP verlangt keine Weitergabe fremder Tokens und empfiehlt enge Scopes

## Behauptung

MCP-Clients handeln für einen Ressourceninhaber, sollen nur nötige Scopes anfordern, und Server dürfen keine fremden Tokens annehmen.

## Beleg

> making protected resource requests on behalf of a resource owner.

— [Rohauszug mcp-authorization](../sources/raw/mcp-authorization.md#delegation)

> MCP clients SHOULD follow the principle of least privilege by requesting only the scopes necessary for their intended operations.

— [Rohauszug mcp-authorization](../sources/raw/mcp-authorization.md#least-privilege)

> MCP servers MUST NOT accept or transit any other tokens.

— [Rohauszug mcp-authorization](../sources/raw/mcp-authorization.md#token)

## Prüfung

Am 2026-12-22 gegen den Rohauszug und das Original geprüft. Die Zitate belegen die Position der Quelle, nicht ihre Wirksamkeit.

## Sichere Formulierung

Nach der MCP-Spezifikation 2026-07-28 sollen Clients nur nötige Scopes anfordern; Server dürfen keine fremden Tokens annehmen oder weiterreichen.

## Grenzen

Protokollregel; ob ein Konnektor sie einhält, ist je Fall zu prüfen.
