# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/integrated_auction/tooltips/auction_event_banner_tooltip_model.py
from frameworks.wulf import ViewModel

class AuctionEventBannerTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(AuctionEventBannerTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsAvailable(self):
        return self._getBool(0)

    def setIsAvailable(self, value):
        self._setBool(0, value)
        return

    def getTimerValue(self):
        return self._getNumber(1)

    def setTimerValue(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(AuctionEventBannerTooltipModel, self)._initialize()
        self._addBoolProperty('isAvailable', False)
        self._addNumberProperty('timerValue', 0)
        return
