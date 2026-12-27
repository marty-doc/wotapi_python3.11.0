# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/random_quest_tooltip_model.py
from frameworks.wulf import ViewModel

class RandomQuestTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(RandomQuestTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getExpireTime(self):
        return self._getNumber(0)

    def setExpireTime(self, value):
        self._setNumber(0, value)
        return

    def getVehicleName(self):
        return self._getString(1)

    def setVehicleName(self, value):
        self._setString(1, value)
        return

    def getCondition(self):
        return self._getString(2)

    def setCondition(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(RandomQuestTooltipModel, self)._initialize()
        self._addNumberProperty('expireTime', 0)
        self._addStringProperty('vehicleName', '')
        self._addStringProperty('condition', '')
        return
