# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/ability_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class AbilityTypeEnum(Enum):
    NONE = 'none'
    SHELLASSAULT = 'shellAssault'
    SHELLCARRIER = 'shellCarrier'
    SHELLSUPPORT = 'shellSupport'
    REPAIRKIT = 'repairKit'
    TURRET = 'turret'
    HEAL = 'heal'
    STEALTH = 'stealth'
    BLIZZARD = 'blizzard'
    RAGE = 'rage'
    JUMP = 'jump'
    MISSILES = 'missiles'
    DART = 'dart'
    SONAR = 'sonar'
    RAM = 'ram'


class AbilityModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=8, commands=0):
        super(AbilityModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return AbilityTypeEnum(self._getString(0))

    def setType(self, value):
        self._setString(0, value.value)
        return

    def getReloadTimeLeft(self):
        return self._getReal(1)

    def setReloadTimeLeft(self, value):
        self._setReal(1, value)
        return

    def getReloadTime(self):
        return self._getReal(2)

    def setReloadTime(self, value):
        self._setReal(2, value)
        return

    def getIsActive(self):
        return self._getBool(3)

    def setIsActive(self, value):
        self._setBool(3, value)
        return

    def getIsTargeting(self):
        return self._getBool(4)

    def setIsTargeting(self, value):
        self._setBool(4, value)
        return

    def getIsEnabled(self):
        return self._getBool(5)

    def setIsEnabled(self, value):
        self._setBool(5, value)
        return

    def getKeyBind(self):
        return self._getString(6)

    def setKeyBind(self, value):
        self._setString(6, value)
        return

    def getDuration(self):
        return self._getReal(7)

    def setDuration(self, value):
        self._setReal(7, value)
        return

    def _initialize(self):
        super(AbilityModel, self)._initialize()
        self._addStringProperty('type', AbilityTypeEnum.NONE.value)
        self._addRealProperty('reloadTimeLeft', 0.0)
        self._addRealProperty('reloadTime', 0.0)
        self._addBoolProperty('isActive', False)
        self._addBoolProperty('isTargeting', False)
        self._addBoolProperty('isEnabled', True)
        self._addStringProperty('keyBind', '')
        self._addRealProperty('duration', 0.0)
        return
