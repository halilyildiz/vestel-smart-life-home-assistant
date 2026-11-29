"""Adapt legacy TD/OV discovery to the command paths used by the official app.

Sources and call chains are recorded in docs/device-families.md. These are
register adapters, not fallbacks for JSON/HCA or third-party transports.
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any


def adapt_legacy_schema(schema: dict[str, Any], family: str) -> dict[str, Any]:
    """Preserve cloud constraints while filling APK-defined register semantics."""
    if family not in {"TD", "OV"}:
        return schema
    result = deepcopy(schema)
    if family == "TD":
        _dryer(result)
    else:
        _oven(result)
    return result


def _dryer(schema: dict[str, Any]) -> None:
    prefix = "LaundryCare.TumbleDryer."
    true_fields = {
        prefix + "Option.Delicate", prefix + "Option.Buzzer",
        prefix + "Option.ChildLockState", prefix + "Status.RemoteControl",
        prefix + "Status.PowerStatus.Failure",
    }
    for group in ("options", "status"):
        definitions = schema.get(group, [])
        if not isinstance(definitions, list):
            continue  # The schema validator reports malformed containers.
        for definition in definitions:
            if not isinstance(definition, dict):
                continue
            if definition.get("key") in true_fields and definition.get("valueType") == "Boolean":
                definition.setdefault("commandValue", 1)
            if (definition.get("key") == prefix + "Option.DelayTimer"
                    and definition.get("commandName") == "TDDTIMR"):
                # HourToTDDelayTimerDomain uses hours*60 + minutes; the cloud
                # mapper writes all 16 bits, regardless of the demo's 1-bit tag.
                definition.update(valueType="Integer", position=0, length=16)
                limits = definition.get("valueLimits")
                if isinstance(limits, dict):
                    for name in ("min", "max", "step", "scale"):
                        value = limits.get(name)
                        if isinstance(value, str) and value.isascii() and value.isdecimal():
                            limits[name] = int(value)
    commands = schema.get("commands", [])
    if isinstance(commands, list):
        for definition in commands:
            if (isinstance(definition, dict)
                    and definition.get("key") == prefix + "Command.Start"
                    and definition.get("commandName") == "TDSTART"):
                # BaseTumbleDryerManualPresenter.E -> X -> TDMachineStartDomain
                # -> TDCloudDomainToCloudEntity.c: a 1 pulse, not demo value 2.
                definition.update(commandValue=1, position=0, length=16)
        start = next((field for field in commands if isinstance(field, dict)
                      and field.get("key") == prefix + "Command.Start"
                      and field.get("commandName") == "TDSTART"), None)
        if start and not any(isinstance(field, dict) and field.get("key") == prefix + "Command.Pause" for field in commands):
            commands.append({**start, "key": prefix + "Command.Pause"})
    programs = schema.get("programs", [])
    if not isinstance(programs, list):
        return
    values = []
    for program in programs:
        if isinstance(program, dict) and program.get("commandName") == "TDSELPR":
            # TDProgramDomain(program, dry_target) is packed as [8, 2] bits.
            # Preserve the current target and all remaining bits.
            program.update(position=0, length=8)
            if isinstance(program.get("key"), str):
                values.append({"value": program["key"], "commandValue": program.get("commandValue")})
    status = schema.setdefault("status", [])
    if values and isinstance(status, list) and not any(
        isinstance(field, dict) and field.get("key") == prefix + "Status.SelectedProgram" for field in status
    ):
        status.append({"key": prefix + "Status.SelectedProgram", "valueType": "Enum",
                       "commandName": "TDSELPR", "position": 0, "length": 8, "values": values})


def _oven(schema: dict[str, Any]) -> None:
    # Basic manual cooking uses OVGENMO state values. Chef recipe/session
    # requests need arguments and are not fixed-action buttons.
    commands = schema.get("commands", [])
    opcodes = {"Cooking.Oven.Command." + name: value for name, value in (
        ("Off", 0), ("Config", 1), ("Start", 2), ("Stop", 3), ("Continue", 8)
    )}
    if isinstance(commands, list):
        fixed = []
        deferred = []
        for command in commands:
            if (isinstance(command, dict) and command.get("commandName") == "OVGENMO"
                    and command.get("key") in opcodes):
                command.update(commandValue=opcodes[command["key"]], position=0, length=16)
                fixed.append(command)
            else:
                deferred.append(command)
        schema["commands"] = fixed
        if deferred:
            schema["deferredCommands"] = deferred
    options = schema.get("options", [])
    if isinstance(options, list):
        for option in options:
            if (isinstance(option, dict) and option.get("key") == "Cooking.Oven.Option.Boost"
                    and option.get("valueType") == "Boolean"):
                option.setdefault("commandValue", 1)
    status = schema.get("status", [])
    settings = schema.setdefault("settings", [])
    if isinstance(status, list) and isinstance(settings, list) and not any(
        isinstance(field, dict) and field.get("key") == "Cooking.Oven.Setting.Power" for field in settings
    ):
        power = next((field for field in status if isinstance(field, dict)
                      and field.get("key") == "Cooking.Oven.Status.StandByInfo"
                      and field.get("commandName") == "OVRUNST"), None)
        if power:
            # ProgramStateToDomain -> OVCloudDomainToCloudEntity.h: 1=awake.
            settings.append({"key": "Cooking.Oven.Setting.Power", "valueType": "Boolean",
                             "commandName": "OVRUNST", "position": 0, "length": 1, "commandValue": 1})
