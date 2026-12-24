# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/damage_indicator_tooltip_model.py
from comp7.gui.impl.gen.view_models.views.lobby.enums import StatisticsMode
from frameworks.wulf import ViewModel

class DamageIndicatorTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(DamageIndicatorTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getStatisticsMode(self):
        return StatisticsMode(self._getNumber(0))

    def setStatisticsMode(self, value):
        self._setNumber(0, value.value)
        return

    def getAverageDamageDealt(self):
        return self._getReal(1)

    def setAverageDamageDealt(self, value):
        self._setReal(1, value)
        return

    def getRecordDamageDealt(self):
        return self._getReal(2)

    def setRecordDamageDealt(self, value):
        self._setReal(2, value)
        return

    def getRecordDamageDealtVehicleName(self):
        return self._getString(3)

    def setRecordDamageDealtVehicleName(self, value):
        self._setString(3, value)
        return

    def _initialize(self):
        super(DamageIndicatorTooltipModel, self)._initialize()
        self._addNumberProperty('statisticsMode')
        self._addRealProperty('averageDamageDealt', 0.0)
        self._addRealProperty('recordDamageDealt', 0.0)
        self._addStringProperty('recordDamageDealtVehicleName', '')
        return
