# Troubleshooting

[Home](../README.md) · [Türkçe](troubleshooting.tr.md)

## Common problems

| Problem | What to check |
| --- | --- |
| Sign-in fails | Check the same account in the Vestel app. For a temporary server error, wait before trying again. |
| Home Assistant asks you to sign in again | Complete the integration's sign-in prompt with your current Vestel credentials. |
| An appliance is missing | Check the selected home, device connection and [supported connection types](device-families.md). Look for a notice under **Settings → System → Repairs**. |
| A control is unavailable | Enable remote control on the appliance panel. The selected program, mode or phase may restrict the setting. |
| A change takes time to appear | Wait for the next cloud update. The fallback check runs approximately every 45 seconds. |
| A command was accepted but not confirmed | Check the appliance or official app before retrying. Commands are not automatically resent. |
| A diagnostic or consumption entity is missing | Open the device's entity list and enable it. These entities are disabled by default. Consumption history may not be available for every model. |

## Reporting a problem

[Open an issue](https://github.com/halilyildiz/vestel-smart-life-home-assistant/issues) with:

- Integration and Home Assistant versions.
- Appliance model and Wi-Fi firmware version, if available.
- Steps to reproduce the problem.
- Expected and observed behavior, including whether the official app behaves differently.

Download diagnostics from the integration menu if needed. Review the file before attaching it. Do not share passwords, tokens, MAC addresses, serial numbers or unredacted captures.

## Privacy

Credentials are stored in Home Assistant's integration configuration and sent to the vendor's cloud for authentication. Protect configuration files and backups. The integration does not send credentials to the repository or maintainer.

Diagnostics include selected model/firmware information, capability definitions, device state and command results. Known sensitive values are masked; review the file because future vendor fields may contain private data.

Use [SECURITY.md](../SECURITY.md) to report a security vulnerability privately.

## Removing the integration

Remove its entry under **Settings → Devices & services**, then remove the download in Marketplace and restart Home Assistant. Update automations that used its entities. Appliances remain paired in the official Vestel app.
