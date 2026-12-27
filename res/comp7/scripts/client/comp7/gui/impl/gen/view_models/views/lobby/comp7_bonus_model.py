# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py
from enum import IntEnum
from gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model import IconBonusModel

class DogTagType(IntEnum):
    ENGRAVING = 0
    BACKGROUND = 1


class Comp7BonusModel(IconBonusModel):
    __slots__ = ()

    def __init__(self, properties=15, commands=0):
        super(Comp7BonusModel, self).__init__(properties=properties, commands=commands)
        return

    def getDogTagType(self):
        return DogTagType(self._getNumber(9))

    def setDogTagType(self, value):
        self._setNumber(9, value.value)
        return

    def getIsPeriodic(self):
        return self._getBool(10)

    def setIsPeriodic(self, value):
        self._setBool(10, value)
        return

    def getOverlayType(self):
        return self._getString(11)

    def setOverlayType(self, value):
        self._setString(11, value)
        return

    def getItem(self):
        return self._getString(12)

    def setItem(self, value):
        self._setString(12, value)
        return

    def getGroupName(self):
        return self._getString(13)

    def setGroupName(self, value):
        self._setString(13, value)
        return

    def getClaimed(self):
        return self._getBool(14)

    def setClaimed(self, value):
        self._setBool(14, value)
        return

    def _initialize(self):
        super(Comp7BonusModel, self)._initialize()
        self._addNumberProperty('dogTagType')
        self._addBoolProperty('isPeriodic', False)
        self._addStringProperty('overlayType', '')
        self._addStringProperty('item', '')
        self._addStringProperty('groupName', '')
        self._addBoolProperty('claimed', False)
        return
