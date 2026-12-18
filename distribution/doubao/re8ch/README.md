# Re8ch for 豆包应用插件

The dashboard project uses the public metadata in `plugin-metadata.json` and
the bundled opaque 672×672 JPEG icon. Enterprise certification may remain pending
during development, but the platform requires it before review and release.

- Draft AppID: `db_app_9kIh7uE`
- Draft created: 2026-12-02

After project creation, use the existing remote MCP through the Doubao normal
login adapter. Do not copy tools or create a second administrator plugin. The minimum live acceptance
is the same as the WorkBuddy package: discovery of the V3 entry points,
organization switching with capability refresh, Agent Directory isolation and
one Observability read-only call.

## Platform authentication adapter

Doubao does not consume standard MCP OAuth/DCR directly. The manifest therefore
uses the reviewed tenant-aware adapter at `/tenant-native/doubao/mcp`, marks all
private tools as `login_type: normal`, and declares the platform-specific
`fetch_token_url`, `refresh_token_url` and `delete_userinfo_url` callbacks under
`mcp_server.user_auth`. Those endpoints adapt Doubao tokens into the same Re8ch
identity and active-organization context; they do not create another tool or
organization database. Never replace this with `no_login` or a shared constant
credential.

## Cloud build package

This directory follows the official application scaffold: `manifest.yaml`,
`skill/SKILL.md`, `package.json`, `tsconfig.json`, `src/app.config.ts`, a page,
and a Widget. The manifest uses version 2 and Streamable HTTP and declares the
minimum V3 discovery/read tools with `execution_result` output.

Run the following only in an authenticated Doubao developer environment, where
the platform-provided `dbx` CLI and framework packages are available:

```sh
dbx check --file manifest.yaml --json
dbx build
dbx build --release 1.0.3
```

`dbx build --release` creates a formal version; it does not authorize review or
publication. Before any live preview, add and verify the exact business domain
`tools.service.re8ch.com`. Deploy the unchanged, time-limited verification file
at `https://tools.service.re8ch.com/<generated-filename>` (domain root, not the
MCP path).

The package may be uploaded only after Issue re8ch/service-backend#3995 has
delivered the three auth callbacks and the tenant-aware MCP adapter. Event
callbacks, payment binding and an app certificate are not required for this
MCP-only package.
