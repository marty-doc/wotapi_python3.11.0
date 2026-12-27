# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/game_mode_cell_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.common.vehicle_info_model import VehicleInfoModel

class GameModeCellModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(GameModeCellModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def vehicleInfo(self):
        return self._getViewModel(0)

    @staticmethod
    def getVehicleInfoType():
        return VehicleInfoModel

    def getText(self):
        return self._getString(1)

    def setText(self, value):
        self._setString(1, value)
        return

    def getPoints(self):
        return self._getNumber(2)

    def setPoints(self, value):
        self._setNumber(2, value)
        return

    def getExternalPoints(self):
        return self._getNumber(3)

    def setExternalPoints(self, value):
        self._setNumber(3, value)
        return

    def _initialize(self):
        super(GameModeCellModel, self)._initialize()
        self._addViewModelProperty('vehicleInfo', VehicleInfoModel())
        self._addStringProperty('text', '')
        self._addNumberProperty('points', 0)
        self._addNumberProperty('externalPoints', 0)
        return
