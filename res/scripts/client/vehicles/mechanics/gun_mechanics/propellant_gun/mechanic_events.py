# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/gun_mechanics/propellant_gun/mechanic_events.py
from __future__ import absolute_import
import typing
from cache import last_cached_method
from cgf_events import gun_events
from events_handler import eventHandler
from vehicles.components.component_events import VehicleComponentEventsCoreIntegration
from vehicles.mechanics.mechanic_states import MechanicStatesEvents, IMechanicStatesListenerLogic
if typing.TYPE_CHECKING:
    from vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces import IPropellantGunMechanicState

class PropellantStatesEvents(MechanicStatesEvents):

    def _createCoreIntegration(self):
        return PropellantStatesCoreIntegration(self, self._getComponent())


class PropellantStatesCoreIntegration(VehicleComponentEventsCoreIntegration, IMechanicStatesListenerLogic):

    @eventHandler
    def onStatePrepared(self, state):
        self.__postPropellantChangedEvent(state.lastShotTimestamp, state.lastShotCharge)
        return

    @eventHandler
    def onStateObservation(self, state):
        self.__postPropellantChangedEvent(state.lastShotTimestamp, state.lastShotCharge)
        return

    @last_cached_method()
    def __postPropellantChangedEvent(self, lastShotTimestamp, lastShotCharge):
        gun_events.postVehicularVariablesChangedEvent(self._spaceID, self._vehicleID, self._slotName, {'vehicle/gun/lastSingleShotTimeServer': lastShotTimestamp, 
           'vehicle/gun/lastShotPropellantProgress': lastShotCharge})
        return
