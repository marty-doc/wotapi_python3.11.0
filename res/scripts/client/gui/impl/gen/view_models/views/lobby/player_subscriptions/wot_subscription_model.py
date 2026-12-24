# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/wot_subscription_model.py
from enum import Enum, IntEnum
from gui.impl.gen.view_models.views.lobby.player_subscriptions.subscription_model import SubscriptionModel

class WotSubscriptionStateEnum(Enum):
    INACTIVE = 'Inactive'
    ACTIVE = 'Active'
    CANCELLED = 'Cancelled'


class WotTierEnum(Enum):
    NONE = 'None'
    CORE = 'Core'
    PRO = 'Pro'


class WotPlusPeriodicityEnum(IntEnum):
    P6MONTHS = 6
    P12MONTHS = 12


class WotSubscriptionModel(SubscriptionModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(WotSubscriptionModel, self).__init__(properties=properties, commands=commands)
        return

    def getWotSubscriptionState(self):
        return WotSubscriptionStateEnum(self._getString(8))

    def setWotSubscriptionState(self, value):
        self._setString(8, value.value)
        return

    def getWotTier(self):
        return WotTierEnum(self._getString(9))

    def setWotTier(self, value):
        self._setString(9, value.value)
        return

    def getSubscriptionPeriodicity(self):
        return WotPlusPeriodicityEnum(self._getNumber(10))

    def setSubscriptionPeriodicity(self, value):
        self._setNumber(10, value.value)
        return

    def getIsButtonHighlighted(self):
        return self._getBool(11)

    def setIsButtonHighlighted(self, value):
        self._setBool(11, value)
        return

    def _initialize(self):
        super(WotSubscriptionModel, self)._initialize()
        self._addStringProperty('wotSubscriptionState')
        self._addStringProperty('wotTier')
        self._addNumberProperty('subscriptionPeriodicity')
        self._addBoolProperty('isButtonHighlighted', False)
        return
