---
name: tenant-byoc
description: Register and use organization-owned single- or multi-cluster environments without exposing Kubernetes as a top-level product.
---

# Organization BYOC

Use only `re8ch-tenant`. BYOC is the user-facing boundary for environment,
Kubernetes, node, and multi-cluster capabilities. Present clusters as an
organization-owned environment and expose only exact operations published for
the active organization. Never elevate raw Kubernetes, kubectl, namespace,
node, or SSH operations to the plugin's top-level information architecture.

Register only cluster UID, HTTPS issuer, public-key identity, region, and
declared capabilities. Never request or upload a kubeconfig or private key.
Return enrollment and connection references as opaque and wait for required
approval. A multi-cluster BYOC environment may contain multiple independently
authorized targets; never infer that success on one target proves another is
healthy. Use only Ready, non-revoked connections owned by the active
organization. List before revoke and report pending cleanup when an offline
target cannot complete revocation.
