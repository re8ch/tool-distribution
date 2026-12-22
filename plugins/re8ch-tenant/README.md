# Re8ch Tenant

![Re8ch Tenant](assets/logo.png)

Re8ch Tenant connects Claude to the services of your active RE8CH organization
through one OAuth-protected remote MCP connection
(`https://tools.service.re8ch.com/tenant-native/mcp`). Discover and manage the
services available to that organization, then refresh tools and skills after
an organization switch. There is no separate administrator plugin: you can
select only organizations returned by the server, and each organization
publishes its own services, concrete tools, BYOC environments, and dynamic
skills.

## What the MCP server can do

Depending on the services enabled for your active organization and your
permissions, the server's tools can:

- **Send messages** to recipients through connected services.
- **Publish content** to a selected destination where others may see it.
- **Delete resources**, including database instances. Deletion may permanently
  remove stored data.
- **Change access** by granting or revoking permissions for a resource.

The plugin cannot make payments. Agent Directory is read-only. Messaging
requires a separate messaging tool available in the active organization.

Before taking any of these actions, check the active organization, the target
and the intended effect. Ask for clarification if the recipient, audience,
resource or permission change is unclear.

## What you can ask

- Show the capabilities available to my active RE8CH organization.
- Switch organization and refresh the skills available there.
- Show agents in this organization and what they are doing.

## How it works

Start with `tenant_self_service_capabilities`. After an organization switch,
refresh capabilities, the concrete tool list, and relevant dynamic skills.
Never carry cached grants, instances, bindings, or write assumptions between
organizations.

The information architecture separates generic lifecycle from concrete tools:

- `service_instance_*` remains the abstract lifecycle and binding surface.
- Kubernetes, nodes, SSH, and multi-cluster operations live under BYOC.
- Grafana-backed capabilities are called Observability or Monitoring.
- Harbor-backed capabilities are called Runtime Registry.
- Agent Directory is a flat same-organization Contacts & Directory view with
  liveness and coarse self-reported work status.

Use a concrete provider tool only when the active organization has the required
grant and Ready service binding. Provider names may appear in diagnostics, but
they are not top-level products. Installing the plugin grants no permissions.
Never request passwords, private keys, kubeconfigs, provider credentials, or
Secret values.

See the [RE8CH privacy notice](https://re8ch.github.io/tool-distribution/privacy.html)
for processing and retention details.

## Platform installation

Claude Code:

```sh
/plugin install re8ch-tenant --marketplace re8ch/tool-distribution
```

- Claude and Claude Code load `.claude-plugin/plugin.json` and `.mcp.json`.
- Antigravity and Gemini use the bundle built from
  `distribution/antigravity/re8ch` (`plugin.json` and `mcp_config.json`) plus
  this folder's skills and assets. Browser sign-in uses the same OAuth-protected remote MCP;
  the OAuth provider must allow `https://antigravity.google.com/oauth/callback`.
- Cursor loads `.cursor-plugin/plugin.json`, `.cursor-plugin/mcp.json`, and the
  `skills/` directory. The Cursor-only descriptor contains only `type` and
  `url`; Cursor discovers OAuth from the dedicated tenant-plugin resource
  instead of consuming Claude-specific fields. Team administrators can import
  the repository through `.cursor-plugin/marketplace.json`. Users must then
  enable the plugin for the current workspace or profile and reload the window;
  installation never bypasses browser OAuth or server-side organization grants.

The public product name is **Re8ch** on every platform. The historical
`re8ch-tenant` identifier remains only where changing it would create a new
listing or break installed clients.
