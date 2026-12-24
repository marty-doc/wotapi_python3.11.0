# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/reward_points_place_model.py
from frameworks.wulf import ViewModel

class RewardPointsPlaceModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(RewardPointsPlaceModel, self).__init__(properties=properties, commands=commands)
        return

    def getPlace(self):
        return self._getString(0)

    def setPlace(self, value):
        self._setString(0, value)
        return

    def getPoints(self):
        return self._getNumber(1)

    def setPoints(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(RewardPointsPlaceModel, self)._initialize()
        self._addStringProperty('place', '')
        self._addNumberProperty('points', 0)
        return
