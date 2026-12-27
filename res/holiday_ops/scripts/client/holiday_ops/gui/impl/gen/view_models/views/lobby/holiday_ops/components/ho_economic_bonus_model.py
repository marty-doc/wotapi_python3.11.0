# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_economic_bonus_model.py
from frameworks.wulf import ViewModel

class HoEconomicBonusModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(HoEconomicBonusModel, self).__init__(properties=properties, commands=commands)
        return

    def getBonusName(self):
        return self._getString(0)

    def setBonusName(self, value):
        self._setString(0, value)
        return

    def getBonusValue(self):
        return self._getReal(1)

    def setBonusValue(self, value):
        self._setReal(1, value)
        return

    def _initialize(self):
        super(HoEconomicBonusModel, self)._initialize()
        self._addStringProperty('bonusName', '')
        self._addRealProperty('bonusValue', 0.0)
        return
