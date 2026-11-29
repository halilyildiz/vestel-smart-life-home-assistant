# Device families and protocol evidence

This development branch expands legacy-register discovery from four to eight
families. It is not a claim that all devices in the Vestel app are compatible.
Support is based on the official application's actual model/protocol command
paths together with cloud discovery. Physical ownership/testing of every model
is not a prerequisite. Validation provenance is recorded separately below.

| Family | This branch | APK evidence |
| --- | --- | --- |
| AC, WD, DW, RF | Existing controls | Existing integration coverage |
| WM — standalone washer | Discovery-defined controls | `demo_wm_t225`, `demo_wm_t33t`, `demo_wm_ic`; `WMFORPR`, `WMDCPST`, `WMDOORS` |
| FD — French-door refrigerator | Discovery-defined zone/mode controls | `demo_fd`; FD register mappers |
| TD — tumble dryer | Programs, options, delay, start/pause/resume | Traced presenter/publisher/mapper path; `TDSTART`, `TDDCPST`, `TDSELPR` |
| OV — oven | Manual cooking controls, power, program temperature/options | Traced presenter/status/mapper path; `OVGENMO`, `OVRUNST`, `OVPROSE`, `OVTEMSE` |

WM uses its own discovery values rather than WD program numbers. Remote control
must be enabled, program selection is limited to selection states, and supported
states/phases and included options are enforced. FD uses its own zone definitions;
RF door meanings are not applied to FD. The diagnostics report each device's
`support_level`. Technical entities retain the existing disabled-by-default policy.

## Traced legacy call paths

### Tumble dryer

`BaseTumbleDryerManualPresenter.E` calls `X` outside demo mode, which creates
`TDMachineStartDomain`. `TDCloudInteractorImpl.V` calls `f0`, then
`TDDomainToCloudPublishDTO.d` / `$1.a` loads the selected device and calls
`TDCloudDomainToCloudEntity.c`. That mapper emits **TDSTART=1**, irrespective of
the demo discovery command's value 2. `CloudPublishToCommandMapper` builds the
same `c:<device>,<register><value>` command format used by this integration.
The same pulse drives the app's start/pause control. HA exposes separate start
and pause buttons with state prerequisites; resume uses start while paused.
Readback checks `CurrentProgramState`, not a pulse echo, and never resends it.

Program selection calls `TDProgramDomain(program, currentDryTarget)`. Its fields
are packed with widths `[8, 2]` in `TDCloudDomainToCloudEntity.c`: program in
bits 0–7, dry target in bits 8–9. The adapter preserves neighboring bits and
adds the selected-program status definition from the same discovered programs.
`HourToTDDelayTimerDomain.a` converts hours/minutes to minutes; the mapper writes
the full `TDDTIMR` register. This overrides the demo's misleading one-bit Enum
tag while retaining its range/step and supported-state/phase constraints.
`BaseTumbleDryerManualPresenter.F5` cancels delayed start by sending zero minutes.

Known TD boolean meanings are filled from the same mapper: delicate, buzzer,
child lock, remote control and power-failure flags compare to 1. Unknown boolean
fields do not acquire guessed comparison values. Raw responses are not mutated.

### Oven

`OvenManualPresenter.E` chooses running/config states; `V7` passes the chosen
state through `StatusToStatusDomain.a` to `OVCloudInteractorImpl.n`, and
`OVCloudDomainToCloudEntity.k/l` emits `OVGENMO` with the matching status code.
The cancel dialog sends stopped state 3 through that same path. Manual commands
are Off=0, Config=1, Start=2, Stop=3 and Continue=8, as defined in the schema and
mapper. The separate `ProgramStateToDomain` path writes `OVRUNST` (1=awake).

The adapter honors remote-control/standby prerequisites and program selection
states. `availableTemperatures` overrides the generic temperature range for the
selected program (for example Defrost=30 °C versus Turbo=50–275 °C), and
`includedOptions` controls boost availability. Integer units remain explicit.

Chef commands are distinct parameterized recipe/session operations. The demo's
two `Cooking.Oven.Command.Process` entries use different registers; neither is
converted into an argument-free button. They remain in diagnostics under
`deferredCommands` without blocking ordinary manual cooking controls. Supporting
that recipe workflow is separate from supporting the oven's manual controls.

New numeric readings outside their discovery limits are unavailable. In
particular, FD negative-temperature encodings are not guessed from large unsigned
register values. Explicit, unscaled Celsius/minute schema units are used for HA
sensor metadata; signed/offset encodings still require a matching decoder.

## Services extracted from APK 3.2413.29

Read from Retrofit annotations and call/data mappers in the user-provided APK.
Paths below are relative to the vendor's API base; they do not include account
IDs or credentials. The APK and its full demo assets are not redistributed.

| Route | Purpose / source | Implemented here |
| --- | --- | --- |
| `GET /v1.0/homes/{homeId}/devices` | `HomesApi.c`, `GetDevicesResponseNetworkDTO.Items` | Legacy appliance discovery; counts of other returned collections in diagnostics |
| `GET /v1.0/device/discovery?uuid=…` | Existing legacy capability discovery | Validated register schema, including new families |
| `GET /v1.0/homeappliances/legacy/status?uuid=…` | Existing legacy status | Register decoding |
| `POST /v1.0/customer/devices/{uuid}/legacy/command` | Legacy command route | Eight supported legacy families, with app-derived adapters |
| `GET /v1.0/appliances/{uuid}/status` | `SendNewJsonCommandApi.a` | Not implemented; property/value JSON needs its own decoder |
| `POST /v1.0/appliances/{uuid}/command` | `SendNewJsonCommandApi.b` | Not implemented; separate request DTO and readback semantics |
| `GET /v1.0/homeappliances/{uuid}/status/all` | `HCAApi.a` | Not implemented; component-based state |
| `POST /v1.0/customer/devices/{uuid}/command` | `HCAApi.c` | Not implemented; component/program/option DTO |
| `GET /v1.0/appliances/{uuid}/discovery` | `LockDeviceApi.b` | Not implemented; lock-specific schema |

The home response has separate `homeappliances`, `nonSmartDevices`, `televisions`,
`pairedDevices`, `partnerDevices`, `chargers`, and `thirdpartyDevices` collections.
`Api.devices()` never concatenates these into the legacy register pipeline.
Diagnostics retain counts only, without third-party IDs or login data.

`CloudSignInRepositoryImpl` separately injects a `TuyaInteractor` and
`DreameSdkWrapper` and has separate sign-in/home-binding operations. Therefore a
successful Vestel login is not proof that third-party devices can use the legacy
transport. Device icons are not evidence of a compatible command format.

## Remaining work

1. Implement the parameterized Oven Chef recipe/session workflow separately
   from manual program controls; keep register identity and required arguments.
2. Implement separate JSON/HCA transport adapters with fixture-based status,
   constraint and command/readback contracts. Do not retry writes on uncertainty.
3. Add Tuya/Dreame account/home adapters and native HA platforms for their devices.
   Determine which models/providers are returned instead of assuming every product
   category uses a particular SDK. TVs/chargers/locks likewise need their own
   discovery and platform mappings. Standalone freezer support must be tied to
   the actual returned family/schema; the app's freezer icon is insufficient.
4. Record new model/protocol variants against their actual app path and discovery
   schema. Physical reports are useful feedback, not a gate for APK-backed support.

## Offline evidence

APK base SHA-256:
`7e5a1555e3adb191c029138da104140a3e9ee8fbf970ffc4638993c8c35b005d`.

All six local demo descriptions listed above passed discovery preparation and
entity creation/property access across the eight existing HA platforms using the
test runtime and synthetic register values. This is not a live cloud test, a
physical appliance test, or validation of every mode/option combination. Public
tests use minimal synthetic protocol examples rather than copying APK assets.
