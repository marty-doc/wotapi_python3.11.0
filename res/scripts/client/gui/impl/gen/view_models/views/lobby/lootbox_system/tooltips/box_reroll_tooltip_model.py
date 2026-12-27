# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_reroll_tooltip_model.py
from frameworks.wulf import Array, ViewModel

class BoxRerollTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(BoxRerollTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getCurrency(self):
        return self._getString(0)

    def setCurrency(self, value):
        self._setString(0, value)
        return

    def getPrices(self):
        return self._getArray(1)

    def setPrices(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getPricesType():
        return int

    def getRerollAttempts(self):
        return self._getNumber(2)

    def setRerollAttempts(self, value):
        self._setNumber(2, value)
        return

    def getEventName(self):
        return self._getString(3)

    def setEventName(self, value):
        self._setString(3, value)
        return

    def _initialize(self):
        super(BoxRerollTooltipModel, self)._initialize()
        self._addStringProperty('currency', '')
        self._addArrayProperty('prices', Array())
        self._addNumberProperty('rerollAttempts', 0)
        self._addStringProperty('eventName', '')
        return
