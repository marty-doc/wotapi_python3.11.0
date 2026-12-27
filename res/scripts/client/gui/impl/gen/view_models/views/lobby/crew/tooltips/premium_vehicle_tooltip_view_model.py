# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/premium_vehicle_tooltip_view_model.py
from frameworks.wulf import ViewModel

class PremiumVehicleTooltipViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(PremiumVehicleTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getVehTypeName(self):
        return self._getString(0)

    def setVehTypeName(self, value):
        self._setString(0, value)
        return

    def getNationName(self):
        return self._getString(1)

    def setNationName(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(PremiumVehicleTooltipViewModel, self)._initialize()
        self._addStringProperty('vehTypeName', '')
        self._addStringProperty('nationName', '')
        return
