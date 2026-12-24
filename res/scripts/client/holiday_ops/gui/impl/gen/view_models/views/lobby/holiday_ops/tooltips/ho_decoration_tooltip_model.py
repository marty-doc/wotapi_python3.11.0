# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_decoration_tooltip_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class HoDecorationTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(HoDecorationTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getName(self):
        return self._getResource(0)

    def setName(self, value):
        self._setResource(0, value)
        return

    def getDescription(self):
        return self._getResource(1)

    def setDescription(self, value):
        self._setResource(1, value)
        return

    def getCount(self):
        return self._getNumber(2)

    def setCount(self, value):
        self._setNumber(2, value)
        return

    def getType(self):
        return self._getString(3)

    def setType(self, value):
        self._setString(3, value)
        return

    def getIcon(self):
        return self._getResource(4)

    def setIcon(self, value):
        self._setResource(4, value)
        return

    def getDropSource(self):
        return self._getString(5)

    def setDropSource(self, value):
        self._setString(5, value)
        return

    def getCustomizationObject(self):
        return self._getString(6)

    def setCustomizationObject(self, value):
        self._setString(6, value)
        return

    def _initialize(self):
        super(HoDecorationTooltipModel, self)._initialize()
        self._addResourceProperty('name', R.invalid())
        self._addResourceProperty('description', R.invalid())
        self._addNumberProperty('count', 0)
        self._addStringProperty('type', '')
        self._addResourceProperty('icon', R.invalid())
        self._addStringProperty('dropSource', '')
        self._addStringProperty('customizationObject', '')
        return
