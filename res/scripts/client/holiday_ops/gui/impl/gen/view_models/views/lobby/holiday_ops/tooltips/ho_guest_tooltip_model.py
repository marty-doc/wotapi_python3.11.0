# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_guest_tooltip_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class GuestType(Enum):
    HO_SACK_OWNER = 'ho_sack_owner'


class HoGuestTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(HoGuestTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getGuestType(self):
        return GuestType(self._getString(0))

    def setGuestType(self, value):
        self._setString(0, value.value)
        return

    def _initialize(self):
        super(HoGuestTooltipModel, self)._initialize()
        self._addStringProperty('guestType')
        return
