# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py
from frameworks.wulf import ViewModel

class SkillProgressionModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(SkillProgressionModel, self).__init__(properties=properties, commands=commands)
        return

    def getCurrentXpValue(self):
        return self._getNumber(0)

    def setCurrentXpValue(self, value):
        self._setNumber(0, value)
        return

    def getTotalXpValue(self):
        return self._getNumber(1)

    def setTotalXpValue(self, value):
        self._setNumber(1, value)
        return

    def getSkillProgress(self):
        return self._getNumber(2)

    def setSkillProgress(self, value):
        self._setNumber(2, value)
        return

    def getDiscountValue(self):
        return self._getNumber(3)

    def setDiscountValue(self, value):
        self._setNumber(3, value)
        return

    def getZeroSkillsCount(self):
        return self._getNumber(4)

    def setZeroSkillsCount(self, value):
        self._setNumber(4, value)
        return

    def getIsLocked(self):
        return self._getBool(5)

    def setIsLocked(self, value):
        self._setBool(5, value)
        return

    def getIsMaxSkillLevel(self):
        return self._getBool(6)

    def setIsMaxSkillLevel(self, value):
        self._setBool(6, value)
        return

    def _initialize(self):
        super(SkillProgressionModel, self)._initialize()
        self._addNumberProperty('currentXpValue', 0)
        self._addNumberProperty('totalXpValue', 0)
        self._addNumberProperty('skillProgress', 0)
        self._addNumberProperty('discountValue', 0)
        self._addNumberProperty('zeroSkillsCount', 0)
        self._addBoolProperty('isLocked', False)
        self._addBoolProperty('isMaxSkillLevel', False)
        return
