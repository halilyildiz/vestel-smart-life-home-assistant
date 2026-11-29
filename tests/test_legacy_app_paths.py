"""Contracts derived from traced APK call paths, not demo assumptions."""

import copy
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, patch

from test_families import enum, new_appliance
from custom_components.vestel_appliances.coordinator import Coordinator
from custom_components.vestel_appliances.discovery import prepare_discovery
from custom_components.vestel_appliances.fields import SchemaError
from custom_components.vestel_appliances.protocol import Device


def dryer():
    state = new_appliance('TD')
    prefix = 'LaundryCare.TumbleDryer.'
    state.discovery['programs'] = [
        {'key':prefix+'Program.Cotton','valueType':'Enum','commandName':'TDSELPR','commandValue':2,
         'includedOptions':[{'key':prefix+'Option.Delicate','isSelectable':True}]}]
    state.discovery['options'] = [
        {'key':prefix+'Option.Delicate','commandName':'TDOPDEL','valueType':'Boolean','position':0,'length':1,
         'supportedStates':[{'key':prefix+'Status.CurrentProgramState.Selection'}],
         'supportedPhases':[{'key':prefix+'Status.ProgramPhase.NoExecution'}]},
        {'key':prefix+'Option.DelayTimer','commandName':'TDDTIMR','valueType':'Enum','position':0,'length':1,
         'valueLimits':{'min':'0','max':'1380','step':'60','scale':'0'}}]
    state.discovery['status'].append(enum(prefix+'Status.ProgramPhase','TDPHASE',[('NoExecution',0),('Mainheating',2)]))
    state.discovery=prepare_discovery(state.discovery,'TD')
    state.registers.update(TDSELPR='00769',TDOPDEL='00000',TDDTIMR='00000',TDPHASE='00000')
    return state


def oven():
    state = new_appliance('OV')
    prefix='Cooking.Oven.'
    state.discovery['commands'] += [{'key':prefix+'Command.'+name,'commandName':'OVGENMO','valueType':'Enum','commandValue':value}
                                    for name,value in [('Config',1),('Off',0),('Stop',3),('Continue',8)]]
    state.discovery['commands'] += [
        {'key':prefix+'Command.Process','valueType':'Enum','commandName':'OVCHOPS','values':[]},
        {'key':prefix+'Command.Process','valueType':'Enum','commandName':'OVCHOPR','values':[]}]
    state.discovery['programs'] = [
        {'key':prefix+'Program.Defrost','commandName':'OVPROSE','commandValue':0,'valueType':'Enum',
         'availableTemperatures':{'minTemperature':30,'maxTemperature':30,'incrementValue':5},
         'includedOptions':[{'key':prefix+'Option.SetpointTemperature','isSelectable':True},
                            {'key':prefix+'Option.Boost','isSelectable':False}]},
        {'key':prefix+'Program.Turbo','commandName':'OVPROSE','commandValue':1,'valueType':'Enum',
         'availableTemperatures':{'minTemperature':50,'maxTemperature':275,'incrementValue':5},
         'includedOptions':[{'key':prefix+'Option.SetpointTemperature','isSelectable':True},
                            {'key':prefix+'Option.Boost','isSelectable':True}]}]
    state.discovery['options'] = [
        {'key':prefix+'Option.SetpointTemperature','valueType':'Integer','commandName':'OVTEMSE',
         'valueLimits':{'min':50,'max':275,'step':5,'unit':'celsius'}},
        {'key':prefix+'Option.Boost','valueType':'Boolean','commandName':'OVBSTSE','position':0,'length':1}]
    state.discovery['status'].append(enum(prefix+'Status.SelectedProgram','OVPROSE',[('Defrost',0),('Turbo',1)]))
    state.discovery=prepare_discovery(state.discovery,'OV')
    state.registers.update(OVPROSE='00000',OVTEMSE='00030',OVBSTSE='00000')
    return state


class OfficialAppPaths(unittest.TestCase):
    def test_dryer_program_write_preserves_packed_dry_target_and_other_bits(self):
        state=dryer();program=state.discovery['programs'][0]
        self.assertEqual(state.build([(program['key'],2)]),['TDSELPR00770'])
        expected=state.expected_readback(['TDSELPR00770'],updates=[(program['key'],2)])
        self.assertTrue(expected.matches({'TDSELPR':'00002'}))
        self.assertFalse(expected.matches({'TDSELPR':'00003'}))
        state.registers['TDSELPR']='00770'
        self.assertEqual(state.selected_program(),'LaundryCare.TumbleDryer.Program.Cotton')

    def test_dryer_start_uses_app_pulse_not_demo_value_and_confirms_state(self):
        state=dryer();key='LaundryCare.TumbleDryer.Command.Start'
        self.assertEqual(state.command(key),'TDSTART00001')
        expected=state.expected_readback(['TDSTART00001'],command=key)
        self.assertFalse(expected.matches({'TDSTART':'00001','TDDCPST':'00001'}))
        self.assertTrue(expected.matches({'TDDCPST':'00002'}))
        self.assertTrue(expected.matches({'TDDCPST':'00003'}))
        self.assertFalse(expected.matches({'TDDCPST':'00004'}))

    def test_dryer_pause_and_resume_share_pulse_but_different_result_states(self):
        state=dryer();state.registers['TDDCPST']='00002'
        key='LaundryCare.TumbleDryer.Command.Pause'
        self.assertEqual(state.command(key),'TDSTART00001')
        expected=state.expected_readback(['TDSTART00001'],command=key)
        self.assertFalse(expected.matches({'TDDCPST':'00002'}))
        self.assertTrue(expected.matches({'TDDCPST':'00004'}))
        with self.assertRaises(SchemaError):state.command('LaundryCare.TumbleDryer.Command.Start')
        state.registers['TDDCPST']='00004'
        self.assertEqual(state.command('LaundryCare.TumbleDryer.Command.Start'),'TDSTART00001')

    def test_dryer_delay_is_full_register_minutes_and_cancellable_with_zero(self):
        state=dryer();key='LaundryCare.TumbleDryer.Option.DelayTimer'
        self.assertEqual(state.build([(key,120)]),['TDDTIMR00120'])
        self.assertEqual(state.build([(key,0)]),['TDDTIMR00000'])
        with self.assertRaises(SchemaError):state.build([(key,61)])
        with self.assertRaises(SchemaError):state.build([(key,1440)])

    def test_dryer_respects_remote_state_and_phase_constraints(self):
        state=dryer();key='LaundryCare.TumbleDryer.Option.Delicate'
        self.assertEqual(state.build([(key,1)]),['TDOPDEL00001'])
        state.registers['TDPHASE']='00002'
        with self.assertRaises(SchemaError):state.build([(key,1)])
        state.registers['TDPHASE']='00000';state.registers['TDREMTC']='00000'
        with self.assertRaises(SchemaError):state.build([(key,1)])

    def test_oven_chef_duplicates_do_not_disable_manual_controls(self):
        state=oven()
        self.assertEqual(len(state.discovery['deferredCommands']),2)
        self.assertEqual(state.command('Cooking.Oven.Command.Start'),'OVGENMO00002')
        self.assertFalse(any(field['key'].endswith('.Process') for field in state.discovery['commands']))

    def test_oven_program_temperature_range_overrides_generic_limits(self):
        state=oven();key='Cooking.Oven.Option.SetpointTemperature'
        self.assertEqual(state.build([(key,30)]),['OVTEMSE00030'])
        with self.assertRaises(SchemaError):state.build([(key,50)])
        with self.assertRaises(SchemaError):state.build([('Cooking.Oven.Option.Boost',1)])
        state.registers['OVPROSE']='00001'
        self.assertEqual(state.build([(key,180)]),['OVTEMSE00180'])
        with self.assertRaises(SchemaError):state.build([(key,182)])
        with self.assertRaises(SchemaError):state.build([(key,280)])

    def test_oven_power_remote_and_manual_command_state_transitions(self):
        state=oven();state.registers['OVRUNST']='00000'
        with self.assertRaises(SchemaError):state.command('Cooking.Oven.Command.Start')
        self.assertEqual(state.build([('Cooking.Oven.Setting.Power',1)]),['OVRUNST00001'])
        state.registers['OVRUNST']='00001'
        self.assertEqual(state.command('Cooking.Oven.Command.Start'),'OVGENMO00002')
        state.registers['OVGENMO']='00002'
        self.assertEqual(state.command('Cooking.Oven.Command.Stop'),'OVGENMO00003')
        with self.assertRaises(SchemaError):state.build([('Cooking.Oven.Program.Turbo',1)])
        state.registers['OVGENMO']='00003'
        self.assertEqual(state.command('Cooking.Oven.Command.Continue'),'OVGENMO00008')
        expected=state.expected_readback(['OVGENMO00008'],command='Cooking.Oven.Command.Continue')
        self.assertTrue(expected.matches({'OVGENMO':'00002'}))
        self.assertTrue(expected.matches({'OVGENMO':'00008'}))
        state.registers['OVREMOT']='00000'
        with self.assertRaises(SchemaError):state.command('Cooking.Oven.Command.Off')

    def test_adaptation_is_non_mutating_idempotent_and_does_not_change_other_families(self):
        for state in (dryer(),oven()):
            before=copy.deepcopy(state.discovery)
            self.assertEqual(prepare_discovery(state.discovery,state.family),before)
            self.assertEqual(state.discovery,before)

    def test_demo_opcode_does_not_override_traced_oven_status_mapper(self):
        state=oven()
        state.find_suffix('.Command.Start','commands')['commandValue']=99
        state.discovery=prepare_discovery(state.discovery,'OV')
        self.assertEqual(state.command('Cooking.Oven.Command.Start'),'OVGENMO00002')


class AppPathReadback(unittest.IsolatedAsyncioTestCase):
    async def test_dryer_coordinator_sends_once_and_confirms_program_state(self):
        state=dryer()
        api=SimpleNamespace(devices=AsyncMock(return_value=[state.metadata]),
            status=AsyncMock(side_effect=[state.registers,{**state.registers,'TDDCPST':'00002'}]),send=AsyncMock())
        coordinator=Coordinator(None,SimpleNamespace(data={'home_id':'synthetic-home'}),api)
        coordinator.data={state.metadata['deviceId']:state}
        with patch('custom_components.vestel_appliances.coordinator.asyncio.sleep',new=AsyncMock()):
            result=await coordinator.apply(state.metadata['deviceId'],command='LaundryCare.TumbleDryer.Command.Start')
        self.assertTrue(result['readback_confirmed'])
        api.send.assert_awaited_once_with(state.metadata,'TDSTART00001')
