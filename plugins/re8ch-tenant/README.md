# Re8ch Tenant

![Re8ch Tenant](assets/logo.png)

Re8ch Tenant connects Claude to the services of your active RE8CH organization
through one OAuth-protected remote MCP connection
(`https://tools.service.re8ch.com/tenant-native/mcp`). Discover and manage the
services available to that organization, then refresh tools after an
organization switch. There is no separate administrator plugin: you can
select only organizations returned by the server, and each organization
publishes its own services, concrete tools, and BYOC environments.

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
- Switch organization and refresh what is available there.
- Show agents in this organization and what they are doing.

## How it works

Start with `tenant_self_service_capabilities`. After an organization switch,
refresh capabilities and the concrete tool list. Reviewed workflows listed by
`dynamic_skill_search` are shown to you and followed only after you confirm.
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

## Installation

Claude Code:

```sh
/plugin install re8ch-tenant --marketplace re8ch/tool-distribution
```

Claude loads `.claude-plugin/plugin.json` and `.mcp.json`. Sign-in uses
browser OAuth against the same RE8CH endpoint; installing the plugin grants no
permissions.
