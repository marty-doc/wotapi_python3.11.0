# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/exchange/exchange_rate_model.py
from frameworks.wulf import ViewModel

class ExchangeRateModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(ExchangeRateModel, self).__init__(properties=properties, commands=commands)
        return

    def getGoldRateValue(self):
        return self._getNumber(0)

    def setGoldRateValue(self, value):
        self._setNumber(0, value)
        return

    def getResourceRateValue(self):
        return self._getNumber(1)

    def setResourceRateValue(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(ExchangeRateModel, self)._initialize()
        self._addNumberProperty('goldRateValue', 1)
        self._addNumberProperty('resourceRateValue', 1)
        return
