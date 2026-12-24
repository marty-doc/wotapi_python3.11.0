# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_market_lack_the_res_tooltip_model.py
from frameworks.wulf import ViewModel

class HoMarketLackTheResTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(HoMarketLackTheResTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getResourceType(self):
        return self._getString(0)

    def setResourceType(self, value):
        self._setString(0, value)
        return

    def getShortageValue(self):
        return self._getNumber(1)

    def setShortageValue(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(HoMarketLackTheResTooltipModel, self)._initialize()
        self._addStringProperty('resourceType', '')
        self._addNumberProperty('shortageValue', 0)
        return
