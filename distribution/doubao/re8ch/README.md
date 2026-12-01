# Re8ch for 豆包应用插件

The dashboard project uses the public metadata in `plugin-metadata.json` and
the bundled opaque 672×672 JPEG icon. Enterprise certification may remain pending
during development, but the platform requires it before review and release.

- Draft AppID: `db_app_9kIh7uE`
- Draft created: 2026-12-02

After project creation, use the existing remote MCP and browser OAuth. Do not
copy tools or create a second administrator plugin. The minimum live acceptance
is the same as the WorkBuddy package: discovery of the V3 entry points,
organization switching with capability refresh, Agent Directory isolation and
one Observability read-only call.

## Platform authentication gap

The current Doubao manifest does not consume standard MCP OAuth/DCR directly.
For an external MCP it requires platform-specific `fetch_token_url`,
`refresh_token_url` and `delete_userinfo_url` callbacks under
`mcp_server.user_auth`. The Re8ch draft must not be released with `no_login` or
a shared constant credential because either would break per-user organization
isolation. A thin reviewed auth bridge is required before a test version can
pass the V3 acceptance cases.
