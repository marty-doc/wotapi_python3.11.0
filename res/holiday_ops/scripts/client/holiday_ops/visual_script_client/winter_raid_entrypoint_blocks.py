# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/visual_script_client/winter_raid_entrypoint_blocks.py
from __future__ import absolute_import
import typing
from holiday_ops.visual_script_client.ho_blocks import NewYearMeta
from visual_script import ASPECT
from visual_script.block import Block
from visual_script.dependency import dependencyImporter
from visual_script.type import VScriptEnum
from holiday_ops_common.ho_constants import EntrypointState
dependency, grinch_skeletons_battle_controller, grinch_skeletons_progression_controller, periodic_battles_models = dependencyImporter('helpers.dependency', 'grinch.skeletons.battle_controller', 'grinch_progression.skeletons.game_controller', 'gui.periodic_battles.models')
PeriodType = periodic_battles_models.PeriodType

class WinterRaidEntrypointStateEnum(VScriptEnum):

    @classmethod
    def slotType(cls):
        return 'EWinterRaidEntrypointState'

    @classmethod
    def vs_enum(cls):
        return EntrypointState

    @classmethod
    def vs_aspects(cls):
        return [
         ASPECT.CLIENT, ASPECT.HANGAR]


def _getEntrypointState(grinchCtrl):
    if not grinchCtrl.isEnabled():
        return EntrypointState.UNAVAILABLE
    if grinchCtrl.isFrozen():
        return EntrypointState.UNAVAILABLE
    periodType = grinchCtrl.getPeriodInfo().periodType
    if periodType == PeriodType.AVAILABLE:
        return EntrypointState.OPEN
    if periodType in (PeriodType.AFTER_CYCLE, PeriodType.AFTER_SEASON):
        return EntrypointState.POST_BATTLES
    if periodType in (
     PeriodType.BEFORE_SEASON, PeriodType.BEFORE_CYCLE, PeriodType.BETWEEN_CYCLES, PeriodType.BETWEEN_SEASONS):
        return EntrypointState.PRE_BATTLES
    if periodType == PeriodType.FROZEN:
        return EntrypointState.UNAVAILABLE
    return EntrypointState.UNAVAILABLE


class GetWinterRaidState(Block, NewYearMeta):
    __grinchCtrl = dependency.descriptor(grinch_skeletons_battle_controller.IGrinchController)

    def __init__(self, *args, **kwargs):
        super(GetWinterRaidState, self).__init__(*args, **kwargs)
        self._state = self._makeDataOutputSlot('state', WinterRaidEntrypointStateEnum.slotType(), self._execute)
        return

    def _execute(self):
        self._state.setValue(_getEntrypointState(self.__grinchCtrl).value)
        return


class OnWinterRaidStateChanged(Block, NewYearMeta):
    __grinchCtrl = dependency.descriptor(grinch_skeletons_battle_controller.IGrinchController)

    def __init__(self, *args, **kwargs):
        super(OnWinterRaidStateChanged, self).__init__(*args, **kwargs)
        self._out = self._makeEventOutputSlot('out')
        self._state = self._makeDataOutputSlot('state', WinterRaidEntrypointStateEnum.slotType(), None)
        return

    def onStartScript(self):
        self.__grinchCtrl.onPrimeTimeStatusUpdated += self.update
        self.__grinchCtrl.onConfigChanged += self.update
        return

    def onFinishScript(self):
        self.__grinchCtrl.onPrimeTimeStatusUpdated -= self.update
        self.__grinchCtrl.onConfigChanged -= self.update
        return

    def update(self, *_):
        self._state.setValue(_getEntrypointState(self.__grinchCtrl).value)
        self._out.call()
        return
