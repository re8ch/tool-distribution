---
name: tenant-registry
description: Compatibility route for the cloud Re8ch tenant registry workflow; use Runtime Registry terminology and current organization capabilities.
---

# RE8CH Runtime Registry Compatibility

This skill preserves the cloud plugin's `tenant-registry` routing contract.
Present the capability as **Runtime Registry**, not Harbor or a separate
administrator product. Resolve the authenticated active organization and call
`tenant_self_service_capabilities` before using registry or runtime-image tools.

Follow the `runtime-registry` skill for discovery, catalog, build, and managed
image operations. Never expose registry passwords, robot credentials, tokens,
internal endpoints, or provider credentials. A listed capability or image does
not prove provider health.
