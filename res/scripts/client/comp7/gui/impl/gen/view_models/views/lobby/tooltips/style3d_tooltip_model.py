# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/style3d_tooltip_model.py
from frameworks.wulf import ViewModel

class Style3dTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(Style3dTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getStyleId(self):
        return self._getNumber(0)

    def setStyleId(self, value):
        self._setNumber(0, value)
        return

    def getVehicles(self):
        return self._getString(1)

    def setVehicles(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(Style3dTooltipModel, self)._initialize()
        self._addNumberProperty('styleId', 0)
        self._addStringProperty('vehicles', '')
        return
