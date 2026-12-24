# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py
from enum import Enum, IntEnum
from frameworks.wulf import ViewModel
from gui.impl.wrappers.user_compound_price_model import UserCompoundPriceModel

class ReserveType(Enum):
    PERSONAL = 'personal'
    CLAN = 'clan'
    EVENT = 'event'


class ReserveState(IntEnum):
    INACTIVE = 0
    ACTIVE = 1
    USED = 2


class ReserveKind(Enum):
    GOLD = 'booster_gold'
    CREDITS = 'booster_credits'
    XP = 'booster_xp'
    CREWXP = 'booster_crew_xp'
    FREEXP = 'booster_free_xp'
    FL_XP = 'booster_fl_xp'
    FREEXPCREWXP = 'booster_free_xp_and_crew_xp'
    FREEXPMAINXP = 'booster_free_xp_and_crew_xp'


class BoosterModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=18, commands=0):
        super(BoosterModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def price(self):
        return self._getViewModel(0)

    @staticmethod
    def getPriceType():
        return UserCompoundPriceModel

    def getBoosterID(self):
        return self._getNumber(1)

    def setBoosterID(self, value):
        self._setNumber(1, value)
        return

    def getReserveType(self):
        return ReserveType(self._getString(2))

    def setReserveType(self, value):
        self._setString(2, value.value)
        return

    def getInactivationTime(self):
        return self._getNumber(3)

    def setInactivationTime(self, value):
        self._setNumber(3, value)
        return

    def getInDepot(self):
        return self._getNumber(4)

    def setInDepot(self, value):
        self._setNumber(4, value)
        return

    def getMinBonus(self):
        return self._getNumber(5)

    def setMinBonus(self, value):
        self._setNumber(5, value)
        return

    def getMaxBonus(self):
        return self._getNumber(6)

    def setMaxBonus(self, value):
        self._setNumber(6, value)
        return

    def getTotalDuration(self):
        return self._getNumber(7)

    def setTotalDuration(self, value):
        self._setNumber(7, value)
        return

    def getIsPremium(self):
        return self._getBool(8)

    def setIsPremium(self, value):
        self._setBool(8, value)
        return

    def getState(self):
        return ReserveState(self._getNumber(9))

    def setState(self, value):
        self._setNumber(9, value.value)
        return

    def getIconId(self):
        return self._getString(10)

    def setIconId(self, value):
        self._setString(10, value)
        return

    def getNextExpirationAmount(self):
        return self._getNumber(11)

    def setNextExpirationAmount(self, value):
        self._setNumber(11, value)
        return

    def getNextExpirationTime(self):
        return self._getNumber(12)

    def setNextExpirationTime(self, value):
        self._setNumber(12, value)
        return

    def getWillExpireAfter(self):
        return self._getNumber(13)

    def setWillExpireAfter(self, value):
        self._setNumber(13, value)
        return

    def getInDepotExpirableAmount(self):
        return self._getNumber(14)

    def setInDepotExpirableAmount(self, value):
        self._setNumber(14, value)
        return

    def getReserveKind(self):
        return ReserveKind(self._getString(15))

    def setReserveKind(self, value):
        self._setString(15, value.value)
        return

    def getIsNew(self):
        return self._getBool(16)

    def setIsNew(self, value):
        self._setBool(16, value)
        return

    def getIsExpiringSoon(self):
        return self._getBool(17)

    def setIsExpiringSoon(self, value):
        self._setBool(17, value)
        return

    def _initialize(self):
        super(BoosterModel, self)._initialize()
        self._addViewModelProperty('price', UserCompoundPriceModel())
        self._addNumberProperty('boosterID', -1)
        self._addStringProperty('reserveType')
        self._addNumberProperty('inactivationTime', -1)
        self._addNumberProperty('inDepot', -1)
        self._addNumberProperty('minBonus', -1)
        self._addNumberProperty('maxBonus', 0)
        self._addNumberProperty('totalDuration', 60)
        self._addBoolProperty('isPremium', False)
        self._addNumberProperty('state')
        self._addStringProperty('iconId', '')
        self._addNumberProperty('nextExpirationAmount', 0)
        self._addNumberProperty('nextExpirationTime', 0)
        self._addNumberProperty('willExpireAfter', 0)
        self._addNumberProperty('inDepotExpirableAmount', 0)
        self._addStringProperty('reserveKind')
        self._addBoolProperty('isNew', False)
        self._addBoolProperty('isExpiringSoon', False)
        return
