# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/summary/statistic_item_model.py
from frameworks.wulf import ViewModel

class StatisticItemModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(StatisticItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getMainValue(self):
        return self._getString(1)

    def setMainValue(self, value):
        self._setString(1, value)
        return

    def getAdditionalValue(self):
        return self._getString(2)

    def setAdditionalValue(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(StatisticItemModel, self)._initialize()
        self._addStringProperty('type', 'battles')
        self._addStringProperty('mainValue', '')
        self._addStringProperty('additionalValue', '')
        return
