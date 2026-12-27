# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py
from frameworks.wulf import ViewModel

class RewardPointsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(RewardPointsModel, self).__init__(properties=properties, commands=commands)
        return

    def getTopCount(self):
        return self._getNumber(0)

    def setTopCount(self, value):
        self._setNumber(0, value)
        return

    def getPointsWin(self):
        return self._getNumber(1)

    def setPointsWin(self, value):
        self._setNumber(1, value)
        return

    def getPointsLose(self):
        return self._getNumber(2)

    def setPointsLose(self, value):
        self._setNumber(2, value)
        return

    def getExternalPointsWin(self):
        return self._getNumber(3)

    def setExternalPointsWin(self, value):
        self._setNumber(3, value)
        return

    def getExternalPointsLose(self):
        return self._getNumber(4)

    def setExternalPointsLose(self, value):
        self._setNumber(4, value)
        return

    def getIsSpecial(self):
        return self._getBool(5)

    def setIsSpecial(self, value):
        self._setBool(5, value)
        return

    def _initialize(self):
        super(RewardPointsModel, self)._initialize()
        self._addNumberProperty('topCount', 0)
        self._addNumberProperty('pointsWin', 0)
        self._addNumberProperty('pointsLose', 0)
        self._addNumberProperty('externalPointsWin', 0)
        self._addNumberProperty('externalPointsLose', 0)
        self._addBoolProperty('isSpecial', False)
        return
