# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_restart_tooltip_model.py
from frameworks.wulf import ViewModel

class ChallengesRestartTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(ChallengesRestartTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getRestartCost(self):
        return self._getNumber(0)

    def setRestartCost(self, value):
        self._setNumber(0, value)
        return

    def getCurrency(self):
        return self._getString(1)

    def setCurrency(self, value):
        self._setString(1, value)
        return

    def getFreeRestarts(self):
        return self._getNumber(2)

    def setFreeRestarts(self, value):
        self._setNumber(2, value)
        return

    def getUsedFreeRestarts(self):
        return self._getNumber(3)

    def setUsedFreeRestarts(self, value):
        self._setNumber(3, value)
        return

    def _initialize(self):
        super(ChallengesRestartTooltipModel, self)._initialize()
        self._addNumberProperty('restartCost', 0)
        self._addStringProperty('currency', '')
        self._addNumberProperty('freeRestarts', 0)
        self._addNumberProperty('usedFreeRestarts', 0)
        return
