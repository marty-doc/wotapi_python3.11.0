# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_random_resource_tooltip_model.py
from frameworks.wulf import ViewModel

class HoRandomResourceTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(HoRandomResourceTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getResourceValue(self):
        return self._getNumber(0)

    def setResourceValue(self, value):
        self._setNumber(0, value)
        return

    def getIsShownFromStore(self):
        return self._getBool(1)

    def setIsShownFromStore(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(HoRandomResourceTooltipModel, self)._initialize()
        self._addNumberProperty('resourceValue', 0)
        self._addBoolProperty('isShownFromStore', False)
        return
