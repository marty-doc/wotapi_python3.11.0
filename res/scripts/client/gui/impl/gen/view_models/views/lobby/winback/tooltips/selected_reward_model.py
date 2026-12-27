# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/winback/tooltips/selected_reward_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class SelectedRewardName(Enum):
    VEHICLE_FOR_GIFT = 'vehicleForGift'
    VEHICLE_DISCOUNT = 'vehicleDiscount'
    BLUEPRINTS = 'blueprints'


class SelectedRewardModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(SelectedRewardModel, self).__init__(properties=properties, commands=commands)
        return

    def getName(self):
        return self._getString(0)

    def setName(self, value):
        self._setString(0, value)
        return

    def getVehicleLvl(self):
        return self._getNumber(1)

    def setVehicleLvl(self, value):
        self._setNumber(1, value)
        return

    def getUserName(self):
        return self._getString(2)

    def setUserName(self, value):
        self._setString(2, value)
        return

    def getExpDiscount(self):
        return self._getNumber(3)

    def setExpDiscount(self, value):
        self._setNumber(3, value)
        return

    def getCreditDiscount(self):
        return self._getNumber(4)

    def setCreditDiscount(self, value):
        self._setNumber(4, value)
        return

    def getNation(self):
        return self._getString(5)

    def setNation(self, value):
        self._setString(5, value)
        return

    def getCount(self):
        return self._getNumber(6)

    def setCount(self, value):
        self._setNumber(6, value)
        return

    def _initialize(self):
        super(SelectedRewardModel, self)._initialize()
        self._addStringProperty('name', '')
        self._addNumberProperty('vehicleLvl', 0)
        self._addStringProperty('userName', '')
        self._addNumberProperty('expDiscount', 0)
        self._addNumberProperty('creditDiscount', 0)
        self._addStringProperty('nation', '')
        self._addNumberProperty('count', 0)
        return
