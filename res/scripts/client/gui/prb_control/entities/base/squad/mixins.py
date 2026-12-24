# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/prb_control/entities/base/squad/mixins.py
from gui.prb_control.entities.base.squad.components import SquadRestrictionsProvider

class SquadRestrictionsMixin(object):

    def __init__(self):
        self.__squadRestrictionsProvider = self._createSquadRestrictionsProvider()
        return

    def initRestrictedRoleDataProvider(self, unit):
        self.__squadRestrictionsProvider.init(unit)
        return

    def finiRestrictedRoleDataProvider(self):
        self.__squadRestrictionsProvider.fini()
        return

    def isSquadRestrictionValid(self):
        return self.__squadRestrictionsProvider.isValid()

    def isVehicleSuitableForSquad(self, vehicle):
        hasSlot, _ = self.__squadRestrictionsProvider.hasSlotForVehicle(vehicle, ignoreOwnVehiclesInUnit=True)
        return hasSlot

    def hasSlotForVehicle(self, vehicle):
        return self.__squadRestrictionsProvider.hasSlotForVehicle(vehicle)

    @property
    def squadRestrictions(self):
        raise NotImplementedError
        return

    @classmethod
    def _createSquadRestrictionsProvider(cls):
        return SquadRestrictionsProvider()
