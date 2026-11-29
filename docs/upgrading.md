# Updates and migration

[Home](../README.md) · [Türkçe](upgrading.tr.md)

## Updating through Marketplace

1. Back up Home Assistant.
2. Install the **Vestel Smart Life** update in Marketplace.
3. Restart Home Assistant.

Keep the existing integration entry. Entity IDs, unique IDs and custom integration names are retained. There is no need to remove devices or pair them again in the Vestel app.

Version **0.4.0** adds device-family support without changing the state tokens introduced in 0.3.0.

## Upgrading from a version older than 0.3.0

Version 0.3.0 changed select options, enum sensor states and fan modes to stable tokens. Visible labels are still translated by Home Assistant.

| Previous literal value | Token |
| --- | --- |
| Ekonomi | eco |
| Pamuklu | cotton |
| Soğutma, in an enum option or sensor | cooling |
| Auto, in a climate fan mode | auto |

Review automations, scripts and templates that compare these values. Inspect actual states/options in Home Assistant's state tools rather than copying translated labels. The advanced apply action continues to use vendor-defined integer values.

See the [0.3.0 release notes](releases/0.3.0.md) for the full migration details.

## Repository and integration names

The repository is **halilyildiz/vestel-smart-life-home-assistant** and the integration is **Vestel Smart Life**. The internal domain remains vestel_appliances.

Older default entry names are updated automatically; user-defined names are preserved. Do not delete the configuration entry just to change its display name or repository source.

## Moving from another Vestel integration

Mehmet Aktaş's original integration uses the domain vestel_smarthome. Its configuration and entity IDs are separate.

Install Vestel Smart Life, select the same home and update your dashboards and automations to use the new entities. Disable duplicate automations during the transition. Remove the old entry after checking the replacement.

## Manual installation

Copy the complete custom_components/vestel_appliances folder from the release into your Home Assistant configuration directory, including LICENSE and NOTICE.md. Restart, then add **Vestel Smart Life** under **Settings → Devices & services**.

For a manual update, replace that integration folder while preserving your Home Assistant configuration. To roll back, restore the previous package and the matching backup if needed.
