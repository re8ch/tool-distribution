# Portable MCP Connect contract

`connect.re8ch.com/v1alpha1` is the provider-neutral desired-state contract for
connecting a RE8CH plugin to an MCP server or a host-native bridge. Marketplace
packages project this declaration into provider files; they do not become a
second source of connection truth.

## Boundaries

- `transport` selects Streamable HTTP, legacy SSE, stdio, a reviewed
  platform-native adapter, or a BYOC adapter.
- `authentication` describes the flow. Secret values are never valid document
  fields; every credential is an opaque `secretRef` resolved by the runtime.
- `tenant` makes organization resolution and isolation explicit. Every tenant
  change reauthorizes and rediscovers capabilities.
- `discovery` locates the current server capability schema. Static declarations
  are allowed for legacy hosts but are not runtime authorization evidence.
- `callbacks` declare bounded return, lifecycle, and webhook endpoints.
- `capabilities` is a least-privilege projection. Server authorization remains
  authoritative even when the host advertises a tool.
- `adapters` are versioned references to reviewed implementations. The contract
  deliberately forbids embedded scripts, arbitrary executables, inline login
  forms, and custom secret-bearing blobs.

The schema is alpha because host projections are still evolving. Consumers must
reject unknown `apiVersion` values, while additive fields in a future version
require a deliberate schema upgrade.

## Host projections

Native MCP hosts map Streamable HTTP/SSE and OAuth directly. Conventional app
markets (Slack, Notion, Google Workspace, Feishu, DingTalk, WeCom) use a
`platform-native` adapter that translates host events and OAuth into the same
tenant, discovery, capability, and secret-reference boundaries. `normal-login`
is likewise a reviewed adapter contract, not permission to automate arbitrary
browser credentials.

BYOC uses an adapter reference and an inventory `endpointRef`; it never embeds a
cluster address or credential. A RE8CH runtime must resolve that reference,
verify the target grant and transport, and probe a real consumer before treating
the connection as healthy.

## Compatibility policy

Streamable HTTP is preferred for new remote MCP connections. SSE remains for
legacy clients. OAuth discovery or protected-resource metadata is preferred to
hard-coded endpoints. Provider packages may degrade unsupported features only
when the degradation is declared in `adapters[].degradations` and cannot widen
capabilities or credential sharing.
