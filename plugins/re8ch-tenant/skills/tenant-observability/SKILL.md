---
name: tenant-observability
description: Use Observability or Monitoring capabilities granted to the active RE8CH organization.
---

# Observability and Monitoring

Use only `re8ch-tenant`. Query or manage only organizations, folders,
datasources, dashboards, metrics, traces, and logs returned for the active
organization. Keep generic service-instance lifecycle separate from concrete
monitoring and observability tools.

Call the service Observability or Monitoring in user-facing responses; Grafana
and Victoria are implementation providers. Never request provider API keys,
datasource passwords, or backend credentials. Do not call provider admin APIs,
Kubernetes, or a tenant-specific proxy directly.
