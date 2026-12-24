# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/stronghold_event/stronghold_event_banner_tooltip_view_model.py
from frameworks.wulf import ViewModel

class StrongholdEventBannerTooltipViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(StrongholdEventBannerTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return self._getString(0)

    def setState(self, value):
        self._setString(0, value)
        return

    def getStartDate(self):
        return self._getNumber(1)

    def setStartDate(self, value):
        self._setNumber(1, value)
        return

    def getEndDate(self):
        return self._getNumber(2)

    def setEndDate(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(StrongholdEventBannerTooltipViewModel, self)._initialize()
        self._addStringProperty('state', '')
        self._addNumberProperty('startDate', 0)
        self._addNumberProperty('endDate', 0)
        return
