# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/overview_model.py
from enum import Enum
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.common.vehicle_mechanic_model import VehicleMechanicModel
from gui.impl.gen.view_models.views.lobby.loadout.crew.slot_model import SlotModel

class BenefitsEnum(Enum):
    EXPERIENCE = 'experience'
    CREDITS = 'credits'
    CREWS_TRAIN = 'crewsTrain'
    REPAIR_KIT = 'repairKit'
    BONDS = 'bonds'
    FREE_XP_RESERVE = 'freeXpReserve'


class OverviewModel(ViewModel):
    __slots__ = ('onWatchMechanicsVideo', )

    def __init__(self, properties=5, commands=1):
        super(OverviewModel, self).__init__(properties=properties, commands=commands)
        return

    def getMechanics(self):
        return self._getArray(0)

    def setMechanics(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getMechanicsType():
        return VehicleMechanicModel

    def getHistoricalReference(self):
        return self._getString(1)

    def setHistoricalReference(self, value):
        self._setString(1, value)
        return

    def getCustomDescription(self):
        return self._getString(2)

    def setCustomDescription(self, value):
        self._setString(2, value)
        return

    def getCrew(self):
        return self._getArray(3)

    def setCrew(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getCrewType():
        return SlotModel

    def getBenefits(self):
        return self._getArray(4)

    def setBenefits(self, value):
        self._setArray(4, value)
        return

    @staticmethod
    def getBenefitsType():
        return BenefitsEnum

    def _initialize(self):
        super(OverviewModel, self)._initialize()
        self._addArrayProperty('mechanics', Array())
        self._addStringProperty('historicalReference', '')
        self._addStringProperty('customDescription', '')
        self._addArrayProperty('crew', Array())
        self._addArrayProperty('benefits', Array())
        self.onWatchMechanicsVideo = self._addCommand('onWatchMechanicsVideo')
        return
