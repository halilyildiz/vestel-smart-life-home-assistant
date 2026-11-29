# Compatibility and protocol reference

[Home](../README.md) · [Development](development.md)

## Supported connection

Appliances must belong to the selected Vestel Akıllı Yaşam / Smart Life home and expose a compatible legacy-register capability description.

| Family | Appliance | Supported features |
| --- | --- | --- |
| AC | Air conditioner | Mode, temperature, fan, extras and timers |
| WD | Washer-dryer | Programs, wash/dry options, start/pause and status |
| DW | Dishwasher | Programs, options, start/pause/cancel and status |
| RF | Refrigerator | Temperatures, modes and settings |
| WM | Washing machine | Programs, options, start/pause and status |
| FD | French-door refrigerator | Zone temperatures, modes and status |
| TD | Tumble dryer | Programs, drying options, delay, start/pause/resume and status |
| OV | Oven | Manual programs, temperature, duration, boost, power and start/stop/continue |

Each appliance exposes only the capabilities supplied by its model's discovery description. Remote-control, program, mode and phase restrictions remain in effect.

JSON/HCA variants, Tuya/Dreame devices, TVs and chargers use separate schemas or connection paths and are outside this release. Oven Chef recipe/session operations are also outside the manual cooking controls. A product category in the vendor app does not by itself identify its transport.

## Legacy transport

| Operation | Vendor route |
| --- | --- |
| List appliances | GET /v1.0/homes/{homeId}/devices |
| Read capabilities | GET /v1.0/device/discovery?uuid=… |
| Read register state | GET /v1.0/homeappliances/legacy/status?uuid=… |
| Send command | POST /v1.0/customer/devices/{uuid}/legacy/command |

Other device collections are counted in diagnostics but are not sent through the register transport. Entity identities are based on the device and capability key.

## Dryer adapter

The official app's legacy start/pause path is:

    BaseTumbleDryerManualPresenter.E → X
    → TDMachineStartDomain → TDCloudInteractorImpl.V/f0
    → TDDomainToCloudPublishDTO.d/$1.a
    → TDCloudDomainToCloudEntity.c → TDSTART=1

This pulse takes precedence over the demo description's value 2. Start/resume and pause have separate HA buttons with state prerequisites. Readback checks CurrentProgramState instead of accepting a pulse echo.

TDProgramDomain packs an 8-bit program and a 2-bit drying target into TDSELPR. Program writes preserve the drying target and neighboring bits.

HourToTDDelayTimerDomain converts hours/minutes to minutes, and the mapper writes the full TDDTIMR register. Zero cancels delayed start. Range, step and supported-state/phase constraints are retained.

Known boolean comparisons are supplied from the app mapper. Unknown boolean fields are not assigned guessed meanings.

## Oven adapter

The manual cooking path is:

    OvenManualPresenter.E/V7 → StatusToStatusDomain.a
    → OVCloudInteractorImpl.n → OVCloudDomainToCloudEntity.k/l

OVGENMO uses Off=0, Config=1, Start=2, Stop=3 and Continue=8. OVRUNST controls awake/standby state.

The selected program's availableTemperatures overrides generic temperature limits. For example, Defrost uses 30 °C while Turbo allows 50–275 °C. Included-option rules determine boost availability.

Chef operations require recipe/session arguments. Their duplicate Process keys are retained as deferredCommands in diagnostics rather than being exposed as fixed-action buttons.

## Data interpretation

Explicit, unscaled Celsius/minute units are used for sensor metadata. New-family values outside their declared range are unavailable; unknown signed/offset formats are not guessed. RF door meanings are not applied to FD registers.

Firmware/model changes refresh capability definitions. Commands use current metadata and state, validate constraints, preserve shared fields and confirm readback without automatic replay.

## Evidence

Protocol behavior is derived from APK 3.2413.29 call paths and cloud capability descriptions. Six APK examples cover WM T225/T33T/IC, FD, TD and OV. Local schema/platform checks and public regression tests use separate evidence; public fixtures contain synthetic metadata and values.

APK base SHA-256:

    7e5a1555e3adb191c029138da104140a3e9ee8fbf970ffc4638993c8c35b005d

The APK, decompiled source and full vendor demo assets are not redistributed.
