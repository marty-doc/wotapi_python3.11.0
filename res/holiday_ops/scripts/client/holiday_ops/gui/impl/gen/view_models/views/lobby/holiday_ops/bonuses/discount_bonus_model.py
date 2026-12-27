# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/bonuses/discount_bonus_model.py
from gui.impl.gen.view_models.common.missions.bonuses.bonus_model import BonusModel

class DiscountBonusModel(BonusModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(DiscountBonusModel, self).__init__(properties=properties, commands=commands)
        return

    def getLevel(self):
        return self._getNumber(8)

    def setLevel(self, value):
        self._setNumber(8, value)
        return

    def getDiscount(self):
        return self._getNumber(9)

    def setDiscount(self, value):
        self._setNumber(9, value)
        return

    def getSelectedVehicle(self):
        return self._getString(10)

    def setSelectedVehicle(self, value):
        self._setString(10, value)
        return

    def getVariadicID(self):
        return self._getString(11)

    def setVariadicID(self, value):
        self._setString(11, value)
        return

    def _initialize(self):
        super(DiscountBonusModel, self)._initialize()
        self._addNumberProperty('level', 0)
        self._addNumberProperty('discount', 0)
        self._addStringProperty('selectedVehicle', '')
        self._addStringProperty('variadicID', '')
        return
