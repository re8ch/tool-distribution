---
name: tenant-database
description: Consume PostgreSQL capabilities granted to the authenticated RE8CH tenant.
---

# Tenant Database

Use only `re8ch-tenant`. Discover and plan before provisioning. Show storage,
connection, backup, retention, placement, quota impact, and approval state.
Create, update, suspend, resume, or delete only after explicit instruction.
Storage may expand but never shrink. Treat connection references as opaque;
never expose database passwords, Kubernetes Secrets, node addresses, or Pigsty
credentials. Ordinary tenant operations must not bypass their grant boundary
with database administration tools.

If the active organization publishes a database administration capability, use
only that exact tool and its concrete schema. For example, when
`postgres_admin_sql` is published, use its server-held credential, read-only
inventory first, and its approval ID plus plan hash before any write. Do not
infer that the same capability exists in another organization, retrieve Secret
values, or invent a generic catalog/call bridge.
