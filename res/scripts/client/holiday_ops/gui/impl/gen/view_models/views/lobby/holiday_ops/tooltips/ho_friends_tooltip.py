# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_friends_tooltip.py
from frameworks.wulf import ViewModel

class HoFriendsTooltip(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(HoFriendsTooltip, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getPayload(self):
        return self._getString(1)

    def setPayload(self, value):
        self._setString(1, value)
        return

    def getCooldown(self):
        return self._getNumber(2)

    def setCooldown(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(HoFriendsTooltip, self)._initialize()
        self._addStringProperty('type', '')
        self._addStringProperty('payload', '')
        self._addNumberProperty('cooldown', 0)
        return
