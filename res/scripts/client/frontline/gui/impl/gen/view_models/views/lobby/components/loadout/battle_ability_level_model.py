# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_model.py
from frameworks.wulf import Array, ViewModel
from frontline.gui.impl.gen.view_models.views.lobby.components.loadout.battle_ability_level_param_model import BattleAbilityLevelParamModel

class BattleAbilityLevelModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(BattleAbilityLevelModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getNumber(0)

    def setId(self, value):
        self._setNumber(0, value)
        return

    def getParams(self):
        return self._getArray(1)

    def setParams(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getParamsType():
        return BattleAbilityLevelParamModel

    def _initialize(self):
        super(BattleAbilityLevelModel, self)._initialize()
        self._addNumberProperty('id', 0)
        self._addArrayProperty('params', Array())
        return
