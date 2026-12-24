# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/wdr_banner_tooltip_model.py
from frameworks.wulf import ViewModel

class WdrBannerTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(WdrBannerTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsActive(self):
        return self._getBool(0)

    def setIsActive(self, value):
        self._setBool(0, value)
        return

    def getTimeLeft(self):
        return self._getNumber(1)

    def setTimeLeft(self, value):
        self._setNumber(1, value)
        return

    def getIsBranchClaimEnabled(self):
        return self._getBool(2)

    def setIsBranchClaimEnabled(self, value):
        self._setBool(2, value)
        return

    def getIsBranchClaimed(self):
        return self._getBool(3)

    def setIsBranchClaimed(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(WdrBannerTooltipModel, self)._initialize()
        self._addBoolProperty('isActive', True)
        self._addNumberProperty('timeLeft', 0)
        self._addBoolProperty('isBranchClaimEnabled', True)
        self._addBoolProperty('isBranchClaimed', False)
        return
