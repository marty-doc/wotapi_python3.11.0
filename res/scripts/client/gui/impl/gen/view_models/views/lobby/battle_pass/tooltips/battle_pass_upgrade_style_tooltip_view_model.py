# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_upgrade_style_tooltip_view_model.py
from frameworks.wulf import ViewModel

class BattlePassUpgradeStyleTooltipViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(BattlePassUpgradeStyleTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getStyleId(self):
        return self._getNumber(0)

    def setStyleId(self, value):
        self._setNumber(0, value)
        return

    def getStyleName(self):
        return self._getString(1)

    def setStyleName(self, value):
        self._setString(1, value)
        return

    def getLevel(self):
        return self._getNumber(2)

    def setLevel(self, value):
        self._setNumber(2, value)
        return

    def getVehicles(self):
        return self._getString(3)

    def setVehicles(self, value):
        self._setString(3, value)
        return

    def _initialize(self):
        super(BattlePassUpgradeStyleTooltipViewModel, self)._initialize()
        self._addNumberProperty('styleId', 0)
        self._addStringProperty('styleName', '')
        self._addNumberProperty('level', 0)
        self._addStringProperty('vehicles', '')
        return
