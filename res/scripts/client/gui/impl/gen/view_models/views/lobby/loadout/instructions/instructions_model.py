# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/loadout/instructions/instructions_model.py
from frameworks.wulf import Array
from gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model import BaseLoadoutModel
from gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.battle_booster_slot_model import BattleBoosterSlotModel

class InstructionsModel(BaseLoadoutModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=1):
        super(InstructionsModel, self).__init__(properties=properties, commands=commands)
        return

    def getHasChanges(self):
        return self._getBool(1)

    def setHasChanges(self, value):
        self._setBool(1, value)
        return

    def getAutoloadEnabled(self):
        return self._getBool(2)

    def setAutoloadEnabled(self, value):
        self._setBool(2, value)
        return

    def getCrewInstructions(self):
        return self._getArray(3)

    def setCrewInstructions(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getCrewInstructionsType():
        return BattleBoosterSlotModel

    def getEquipmentInstructions(self):
        return self._getArray(4)

    def setEquipmentInstructions(self, value):
        self._setArray(4, value)
        return

    @staticmethod
    def getEquipmentInstructionsType():
        return BattleBoosterSlotModel

    def _initialize(self):
        super(InstructionsModel, self)._initialize()
        self._addBoolProperty('hasChanges', False)
        self._addBoolProperty('autoloadEnabled', False)
        self._addArrayProperty('crewInstructions', Array())
        self._addArrayProperty('equipmentInstructions', Array())
        return
