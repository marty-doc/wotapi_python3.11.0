# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/economic_bonus_model.py
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_economic_bonus_model import HoEconomicBonusModel

class EconomicBonusModel(HoEconomicBonusModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(EconomicBonusModel, self).__init__(properties=properties, commands=commands)
        return

    def getMaxBonus(self):
        return self._getReal(2)

    def setMaxBonus(self, value):
        self._setReal(2, value)
        return

    def _initialize(self):
        super(EconomicBonusModel, self)._initialize()
        self._addRealProperty('maxBonus', 0.0)
        return
