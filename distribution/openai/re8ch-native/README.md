# Private native Re8ch plugin

This directory is a partial source overlay for the existing private USER plugin
`plugins_6b0dfdb0fbb4819189da794f67f53b3c`, version 1.0.6.
The manifests were read from release
`pluginrel_6b0e3c70bf2881918b7294f4e83b2c04`.
Omitted MCP configuration, existing skills and assets are preserved by Plugin Creator.

This native release uses the existing tenant-native MCP connection. It is separate
from the consumer-only 1.0.3 archive and the reviewed App-backed 1.0.2 installation.
Do not replace either package with this overlay.

The skills document platform_collaboration_adopt (service-backend#3726) and
oauth_application_lifecycle_set (service-backend#3767). Publish the lifecycle
overlay only after its reviewed server image is delivered. A skill is guidance, not executable-tool registration.
Publication acceptance requires: saved version/release readback, loading the new
native release in the client, a fresh authenticated server tools/list, and the
actual executable tool in the model's tool catalog. A stale chat can retain its old
catalog; absence after publishing must be reported as such. Do not claim mail
adoption or Agent authentication succeeded from publication alone.

Publish only the two manifests and changed skill in a ZIP overlay, using the exact
current release ID as the concurrency guard. Preserve audience, identity and MCP
configuration. Record publication and client-listing evidence in Issue #27.


Agent session bootstrap uses the published human-admin-only `platform_agent_session_bootstrap` operation, exact Agent/Cube targets and private metadata-only custody receipts.
