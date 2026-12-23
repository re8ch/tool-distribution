---
name: tenant-observability
description: Read Siren dashboard links and use Observability or Monitoring capabilities granted to the active RE8CH organization.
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

## Siren Observer

For srn.observer or grafana.service.re8ch.com links under /grafana/d/<uid>/<slug>,
treat the UID as a lookup hint. Resolve tenant_organization_context_list and
tenant_self_service_capabilities first. Never switch tenants or grant access
based on a URL, orgId, browser role or shared identity.

Use only operations published for the active organization. Page through
grafana_search_dashboards until an exact UID matches. Stop on missing access.
Read grafana_get_dashboard_panel_queries for that UID. For Prometheus panels,
use grafana_query_prometheus with the returned datasource UID, expression and
requested time range. Resolve dashboard variables from authorized options
before querying. Do not splice unchecked URL values into expressions.
Distinguish missing series from zero and report the sampling interval.
Use the authorized native view for unsupported panels. Never forward cookies.
