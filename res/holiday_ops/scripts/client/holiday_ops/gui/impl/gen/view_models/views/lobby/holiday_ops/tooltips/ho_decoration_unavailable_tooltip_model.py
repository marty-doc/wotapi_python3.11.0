# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_decoration_unavailable_tooltip_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class HoDecorationUnavailableTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(HoDecorationUnavailableTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getToyName(self):
        return self._getResource(1)

    def setToyName(self, value):
        self._setResource(1, value)
        return

    def getDropSource(self):
        return self._getString(2)

    def setDropSource(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(HoDecorationUnavailableTooltipModel, self)._initialize()
        self._addStringProperty('type', '')
        self._addResourceProperty('toyName', R.invalid())
        self._addStringProperty('dropSource', '')
        return
