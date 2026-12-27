# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/exchange/exchange_rate_free_xp_model.py
from frameworks.wulf import Array
from gui.impl.gen.view_models.views.lobby.exchange.exchange_rate_base_model import ExchangeRateBaseModel
from gui.impl.gen.view_models.views.lobby.exchange.exchange_rate_vehicles_selection_model import ExchangeRateVehiclesSelectionModel

class ExchangeRateFreeXpModel(ExchangeRateBaseModel):
    __slots__ = ('onVehiclesSelected', )

    def __init__(self, properties=10, commands=5):
        super(ExchangeRateFreeXpModel, self).__init__(properties=properties, commands=commands)
        return

    def getVehiclesSelection(self):
        return self._getArray(9)

    def setVehiclesSelection(self, value):
        self._setArray(9, value)
        return

    @staticmethod
    def getVehiclesSelectionType():
        return ExchangeRateVehiclesSelectionModel

    def _initialize(self):
        super(ExchangeRateFreeXpModel, self)._initialize()
        self._addArrayProperty('vehiclesSelection', Array())
        self.onVehiclesSelected = self._addCommand('onVehiclesSelected')
        return
