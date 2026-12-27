# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/map_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class SlotStateEnum(Enum):
    EMPTY = 'empty'
    SELECTED = 'selected'
    DISABLED = 'disabled'


class SlotTypeEnum(Enum):
    NONE = 'none'
    PREMIUM = 'premium'
    WOTPLUS = 'wotplus'


class MapModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(MapModel, self).__init__(properties=properties, commands=commands)
        return

    def getCooldownEndTimeInSecs(self):
        return self._getNumber(0)

    def setCooldownEndTimeInSecs(self, value):
        self._setNumber(0, value)
        return

    def getMapId(self):
        return self._getString(1)

    def setMapId(self, value):
        self._setString(1, value)
        return

    def getSlotState(self):
        return SlotStateEnum(self._getString(2))

    def setSlotState(self, value):
        self._setString(2, value.value)
        return

    def getSlotType(self):
        return SlotTypeEnum(self._getString(3))

    def setSlotType(self, value):
        self._setString(3, value.value)
        return

    def _initialize(self):
        super(MapModel, self)._initialize()
        self._addNumberProperty('cooldownEndTimeInSecs', 0)
        self._addStringProperty('mapId', '')
        self._addStringProperty('slotState')
        self._addStringProperty('slotType', SlotTypeEnum.NONE.value)
        return
