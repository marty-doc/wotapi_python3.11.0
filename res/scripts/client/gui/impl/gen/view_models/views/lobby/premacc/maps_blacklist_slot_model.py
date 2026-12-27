# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class MapStateEnum(Enum):
    MAPS_BLACKLIST_SLOT_STATE_ACTIVE = 'active'
    MAPS_BLACKLIST_SLOT_STATE_CHANGE = 'change'
    MAPS_BLACKLIST_SLOT_STATE_DISABLED = 'disabled'
    MAPS_BLACKLIST_SLOT_STATE_COOLDOWN = 'cooldown'
    MAPS_BLACKLIST_SLOT_STATE_SELECTED = 'selected'
    MAPS_BLACKLIST_SLOT_STATE_ACTIVE_NO_HOVER = 'active_no_hover'


class SlotTypeEnum(Enum):
    NONE = 'none'
    PREMIUM = 'premium'
    WOTPLUS = 'wotplus'


class MapsBlacklistSlotModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(MapsBlacklistSlotModel, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return MapStateEnum(self._getString(0))

    def setState(self, value):
        self._setString(0, value.value)
        return

    def getMapId(self):
        return self._getString(1)

    def setMapId(self, value):
        self._setString(1, value)
        return

    def getSeasonId(self):
        return self._getNumber(2)

    def setSeasonId(self, value):
        self._setNumber(2, value)
        return

    def getCooldownTime(self):
        return self._getNumber(3)

    def setCooldownTime(self, value):
        self._setNumber(3, value)
        return

    def getFiltered(self):
        return self._getBool(4)

    def setFiltered(self, value):
        self._setBool(4, value)
        return

    def getSlotType(self):
        return SlotTypeEnum(self._getString(5))

    def setSlotType(self, value):
        self._setString(5, value.value)
        return

    def _initialize(self):
        super(MapsBlacklistSlotModel, self)._initialize()
        self._addStringProperty('state')
        self._addStringProperty('mapId', '')
        self._addNumberProperty('seasonId', 0)
        self._addNumberProperty('cooldownTime', 0)
        self._addBoolProperty('filtered', True)
        self._addStringProperty('slotType', SlotTypeEnum.NONE.value)
        return
