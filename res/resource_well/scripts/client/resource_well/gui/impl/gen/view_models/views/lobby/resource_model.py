# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/resource_model.py
from frameworks.wulf import ViewModel

class ResourceModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(ResourceModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getInventoryCount(self):
        return self._getNumber(1)

    def setInventoryCount(self, value):
        self._setNumber(1, value)
        return

    def getLimit(self):
        return self._getNumber(2)

    def setLimit(self, value):
        self._setNumber(2, value)
        return

    def getBalance(self):
        return self._getNumber(3)

    def setBalance(self, value):
        self._setNumber(3, value)
        return

    def getRate(self):
        return self._getReal(4)

    def setRate(self, value):
        self._setReal(4, value)
        return

    def getTooltipId(self):
        return self._getString(5)

    def setTooltipId(self, value):
        self._setString(5, value)
        return

    def _initialize(self):
        super(ResourceModel, self)._initialize()
        self._addStringProperty('type', '')
        self._addNumberProperty('inventoryCount', 0)
        self._addNumberProperty('limit', 0)
        self._addNumberProperty('balance', 0)
        self._addRealProperty('rate', 0.0)
        self._addStringProperty('tooltipId', '')
        return
