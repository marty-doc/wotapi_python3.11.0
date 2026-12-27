# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/hero_tank_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.views.lobby.hangar.marker_position_model import MarkerPositionModel

class HeroTankModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(HeroTankModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def heroTankMarker(self):
        return self._getViewModel(0)

    @staticmethod
    def getHeroTankMarkerType():
        return MarkerPositionModel

    def getName(self):
        return self._getString(1)

    def setName(self, value):
        self._setString(1, value)
        return

    def getType(self):
        return self._getString(2)

    def setType(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(HeroTankModel, self)._initialize()
        self._addViewModelProperty('heroTankMarker', MarkerPositionModel())
        self._addStringProperty('name', '')
        self._addStringProperty('type', '')
        return
