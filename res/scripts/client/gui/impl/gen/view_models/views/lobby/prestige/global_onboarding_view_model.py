# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/prestige/global_onboarding_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.prestige.prestige_vehicle_model import PrestigeVehicleModel

class GlobalOnboardingViewModel(ViewModel):
    __slots__ = ('onClose', 'onGoToVehicleStatistic')

    def __init__(self, properties=2, commands=2):
        super(GlobalOnboardingViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getEliteVehicleAmount(self):
        return self._getNumber(0)

    def setEliteVehicleAmount(self, value):
        self._setNumber(0, value)
        return

    def getVehicles(self):
        return self._getArray(1)

    def setVehicles(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getVehiclesType():
        return PrestigeVehicleModel

    def _initialize(self):
        super(GlobalOnboardingViewModel, self)._initialize()
        self._addNumberProperty('eliteVehicleAmount', 0)
        self._addArrayProperty('vehicles', Array())
        self.onClose = self._addCommand('onClose')
        self.onGoToVehicleStatistic = self._addCommand('onGoToVehicleStatistic')
        return
