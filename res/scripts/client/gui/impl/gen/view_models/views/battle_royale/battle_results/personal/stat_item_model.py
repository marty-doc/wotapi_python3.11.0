# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/stat_item_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class StatItemModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(StatItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getWreathImage(self):
        return self._getResource(1)

    def setWreathImage(self, value):
        self._setResource(1, value)
        return

    def getCurrentValue(self):
        return self._getNumber(2)

    def setCurrentValue(self, value):
        self._setNumber(2, value)
        return

    def getMaxValue(self):
        return self._getNumber(3)

    def setMaxValue(self, value):
        self._setNumber(3, value)
        return

    def _initialize(self):
        super(StatItemModel, self)._initialize()
        self._addStringProperty('type', '')
        self._addResourceProperty('wreathImage', R.invalid())
        self._addNumberProperty('currentValue', -1)
        self._addNumberProperty('maxValue', -1)
        return
