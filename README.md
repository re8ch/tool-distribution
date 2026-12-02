# RE8CH Tool Distribution

Public, machine-readable distribution catalog for RE8CH platform tools.

- Published page: <https://re8ch.github.io/tool-distribution/>
- Catalog JSON: <https://re8ch.github.io/tool-distribution/catalog.json>

The catalog describes direct MCP endpoints and distribution state across
ChatGPT, ChatGPT Work, Codex, Claude, Claude Code, Cowork, Cursor, Antigravity,
Gemini, WorkBuddy, Coze and Doubao. Every channel is classified as self-service, official-review,
or unavailable so a packaged integration is never confused with vendor
approval. The public Git source contains the installable plugin files. OAuth and server-side roles control access to the tools.

Validate the machine-readable catalog before publication:

```sh
python3 scripts/validate_catalog.py
```

The provider-neutral connection declaration is defined by
[`schemas/connect.schema.json`](schemas/connect.schema.json) and the boundaries
in [`docs/connect-contract.md`](docs/connect-contract.md). Validate its OAuth,
legacy SSE, normal-login adapter, and BYOC examples with:

```sh
python3 -m pip install 'jsonschema==4.26.0'
python3 scripts/validate_connect_contract.py
```

## Install plugins from one Git source

Use `re8ch/tool-distribution` as the marketplace repository in Claude, Claude
Code or Codex. The repository contains both `.claude-plugin/marketplace.json`
and `.agents/plugins/marketplace.json`, with the same six plugin names.

Claude Code:

```sh
claude plugin marketplace add re8ch/tool-distribution
claude plugin install re8ch-tenant@re8ch-tools
```

Codex: add `https://github.com/re8ch/tool-distribution.git` as a Git-source
plugin marketplace, then choose a plugin from `re8ch-tools`. Installing the
files does not grant permission to operate RE8CH services.

The protected PostgreSQL administration resource is packaged separately as
`re8ch-pg-admin@re8ch-tools`. It discovers PG Identity OAuth from the MCP
resource and does not embed a token, client secret or static OAuth client.

WorkBuddy connector bundles are in [`distribution/workbuddy/`](distribution/workbuddy/).

Antigravity and Gemini use the native manifest and MCP configuration in
[`plugins/re8ch-tenant/`](plugins/re8ch-tenant/). Validate and install it with:

```sh
python3 scripts/build_antigravity_re8ch.py
agy plugin validate --strict ./dist/re8ch-antigravity-1.0.3
agy plugin install ./dist/re8ch-antigravity-1.0.3
```

The Doubao channel no longer accepts new publications through Coze as of
2026-07-01. Existing Doubao publications are unaffected; the supported upgrade
path for new deployments is the Coze custom MCP integration using the same
tenant-native endpoint.
