# Security policy

## Reporting a vulnerability

Use [GitHub's private vulnerability reporting](https://github.com/halilyildiz/vestel-smart-life-home-assistant/security/advisories/new) if available. Otherwise, open a non-sensitive issue requesting a private contact channel.

Do not publish vulnerability details, passwords, tokens, signed URLs or unredacted diagnostics.

Include the affected integration/HA versions, device family, reproduction steps and impact. Use synthetic credentials and device identifiers in examples.

## Credentials

The integration authenticates with the vendor cloud over HTTPS and uses temporary AWS IoT credentials over TLS for status updates. Appliance commands use the vendor REST API.

Email, password and refresh tokens are stored in Home Assistant's config-entry storage. The password is retained for authentication fallback. There is no additional integration-specific encryption layer. Protect configuration files and backups.

Credentials are not sent to this repository or its maintainer. Application client configuration in the source is distinct from a user's credentials.

## Diagnostics

Diagnostics include selected technical metadata, capability definitions, device state and command results. Known sensitive values are masked, including nested and repeated values. Review files before sharing them; redaction cannot anticipate every future cloud field.

## Exposed credentials

Remove public attachments containing secrets. Change the affected password and revoke sessions/tokens through the provider where available. Changing a password may not invalidate every token. Reauthenticate the integration and replace exposed backups as needed.

Check [releases](https://github.com/halilyildiz/vestel-smart-life-home-assistant/releases) and [security advisories](https://github.com/halilyildiz/vestel-smart-life-home-assistant/security/advisories) for fixes.
