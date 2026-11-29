# Vestel Smart Life

Control your Vestel home appliances from Home Assistant. Adjust settings, select programs and follow appliance status from one place.

[Türkçe](README.tr.md) · [Installation](#installation) · [Troubleshooting](docs/troubleshooting.md) · [Release notes](https://github.com/halilyildiz/vestel-smart-life-home-assistant/releases)

[![Validation](https://github.com/halilyildiz/vestel-smart-life-home-assistant/actions/workflows/validate.yaml/badge.svg)](https://github.com/halilyildiz/vestel-smart-life-home-assistant/actions/workflows/validate.yaml)

An unofficial community integration for **Vestel Akıllı Yaşam / Smart Life**. Not affiliated with Vestel; does not connect to the Tuya Smart Life app.

## Supported appliances

| Appliance | Controls and status |
| --- | --- |
| Air conditioner | Mode, temperature, fan, supported extras and timers |
| Washing machine | Programs, wash options, start/pause and progress |
| Washer-dryer | Programs, wash/dry options, start/pause and progress |
| Dishwasher | Programs, options, start/pause/cancel and progress |
| Refrigerator, including French-door models | Compartment temperatures, modes and supported settings |
| Tumble dryer | Programs, drying options, delay, start/pause/resume and progress |
| Oven | Manual cooking programs, temperature, duration, boost, power and start/stop/continue |

Appliances must already be paired in the Vestel app. Available features depend on the model, program and remote-control permission. Internet access is required.

Support covers Vestel's legacy cloud connection. Other connection types, robot vacuums, TVs, charging stations and Oven Chef recipe workflows are not included. See [compatibility details](docs/device-families.md).

## Installation

Requires **Home Assistant 2026.11.0 or newer**, Marketplace and a Vestel app account.

1. Open **Marketplace** and search for **Vestel Smart Life**.
2. Open the integration and select **Download**.
3. Restart Home Assistant.
4. Open **Settings → Devices & services → Add integration** and search for **Vestel Smart Life**.
5. Sign in with your Vestel account and select your home.

Supported appliances are added automatically. No YAML configuration is needed. The interface supports English and Turkish.

## Using the integration

Open **Settings → Devices & services → Vestel Smart Life** and select an appliance. Add its controls and sensors to your dashboard using Home Assistant's card editor.

- Enable remote control on the appliance panel when required.
- Some settings are available only during program selection or in a supported mode.
- Newly paired appliances are discovered automatically. Cloud changes may take a short time to appear.
- Technical diagnostics and consumption estimates are disabled by default. Enable individual entities from the appliance's entity list if needed. Consumption figures are estimates, not meter readings.

## Updating

Update through Marketplace, then restart Home Assistant. Keep the existing integration entry; reinstalling it is not required. Read the [update guide](docs/upgrading.md) when upgrading from a version older than 0.3.0 or migrating from another integration.

## Help and privacy

See [troubleshooting](docs/troubleshooting.md). For a bug report, [open an issue](https://github.com/halilyildiz/vestel-smart-life-home-assistant/issues) with the integration/HA versions, device model and reproduction steps.

Credentials are stored in Home Assistant and used to connect to the vendor cloud. Protect configuration files and backups. Review diagnostics before sharing them. For security reports, see [SECURITY.md](SECURITY.md).

## Documentation

- [Troubleshooting](docs/troubleshooting.md)
- [Updates and migration](docs/upgrading.md)
- [Advanced actions](docs/advanced.md)
- [Compatibility](docs/device-families.md)
- [Development](docs/development.md)

## License and acknowledgements

[MIT license](LICENSE). Based on [Mehmet Aktaş's Vestel Smart Home integration](https://github.com/mehmetaktas/ha-vestel-smarthome). See [NOTICE.md](NOTICE.md) for attribution and artwork terms. Both projects' MIT notices are included in the installation package.
