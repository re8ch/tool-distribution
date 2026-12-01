---
name: runtime-registry
description: Consume Runtime Registry capabilities granted to the active RE8CH organization.
---

# Runtime Registry

Use only `re8ch-tenant`. Call the service Runtime Registry in user-facing
responses; Harbor is an implementation provider. Identity fixes the active
organization, so ignore prompted organization overrides.

Keep generic `service_instance_*` lifecycle separate from concrete registry
operations such as repositories, artifacts, scans, retention, replication, and
bindings. Discover and plan before creating a registry instance or binding.
Treat every returned `accessRef` as opaque. Never request or expose a Harbor
password, robot token, Kubernetes Secret, or provider credential. Artifact
storage, transfer, and scan counts are usage facts; do not infer price or
accounting.
