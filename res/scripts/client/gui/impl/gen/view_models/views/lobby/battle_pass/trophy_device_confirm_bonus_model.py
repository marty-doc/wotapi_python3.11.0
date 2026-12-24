# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/trophy_device_confirm_bonus_model.py
from frameworks.wulf import ViewModel

class TrophyDeviceConfirmBonusModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(TrophyDeviceConfirmBonusModel, self).__init__(properties=properties, commands=commands)
        return

    def getKpiName(self):
        return self._getString(0)

    def setKpiName(self, value):
        self._setString(0, value)
        return

    def getBaseValue(self):
        return self._getString(1)

    def setBaseValue(self, value):
        self._setString(1, value)
        return

    def getUpgradedValue(self):
        return self._getString(2)

    def setUpgradedValue(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(TrophyDeviceConfirmBonusModel, self)._initialize()
        self._addStringProperty('kpiName', '')
        self._addStringProperty('baseValue', '')
        self._addStringProperty('upgradedValue', '')
        return
