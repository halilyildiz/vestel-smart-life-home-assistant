# Development

[Home](../README.md) · [Türkçe](development.tr.md)

## Scope

Version 0.4.0 supports the AC, WD, DW, RF, WM, FD, TD and OV legacy-register families. See [device families and protocol behavior](device-families.md).

JSON/HCA, Tuya/Dreame, TV, charger and Oven Chef session adapters are outside this release. Keep new transport work separate from maintenance of the existing adapters.

## Architecture

- The API client handles authentication and vendor REST requests.
- The coordinator discovers devices, caches capabilities and refreshes state.
- Family adapters translate app-specific register semantics into validated definitions.
- Entity platforms expose controls and status using native Home Assistant descriptions.
- MQTT status events request a fresh REST reading; polling remains available if live updates fail.

Commands are serialized per device. Metadata and status are read before each action. A model/firmware change refreshes capabilities before validation. Bit-field updates preserve neighboring settings. Readback confirms the affected fields or the expected state transition; accepted commands are never automatically replayed.

Malformed devices are isolated. Unsupported accounts remain loaded so newly paired supported devices can be discovered. Removed devices become unavailable rather than being deleted from the registry.

Optional consumption history loads in the background. It does not delay appliance controls. Technical diagnostics and estimated-consumption entities are disabled by default.

## Validation

Run from the repository root:

    python -m unittest discover -s tests -v

GitHub Actions runs the test suite, Home Assistant hassfest and Marketplace validation.

Tests use synthetic metadata/register examples and a minimal Home Assistant runtime. APK model descriptions are checked locally; the APK, decompiled source and raw household captures are not distributed. See the compatibility reference for the app-derived call paths.

## Compatibility and contributions

Preserve the integration domain, existing unique IDs and state tokens. Use the model's capability limits and the relevant app command path rather than inventing values.

For a new model, include sanitized discovery/status examples, the applicable transport/family and a regression test for the behavior being added. Never commit account credentials, personal identifiers or signed URLs.

Keep end-user instructions in the English/Turkish READMEs and guides. Describe observable behavior and supported features; put protocol details in developer documentation.
