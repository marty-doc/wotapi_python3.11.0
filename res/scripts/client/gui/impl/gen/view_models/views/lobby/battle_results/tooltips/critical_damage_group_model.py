# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/critical_damage_group_model.py
from frameworks.wulf import ViewModel

class CriticalDamageGroupModel(ViewModel):
    __slots__ = ()
    CRITICAL_DEVICES = 'criticalDevices'
    DESTROYED_DEVICES = 'destroyedDevices'
    DESTROYED_TANKMENS = 'destroyedTankmen'

    def __init__(self, properties=2, commands=0):
        super(CriticalDamageGroupModel, self).__init__(properties=properties, commands=commands)
        return

    def getDamageGroup(self):
        return self._getString(0)

    def setDamageGroup(self, value):
        self._setString(0, value)
        return

    def getValue(self):
        return self._getString(1)

    def setValue(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(CriticalDamageGroupModel, self)._initialize()
        self._addStringProperty('damageGroup', '')
        self._addStringProperty('value', '')
        return
