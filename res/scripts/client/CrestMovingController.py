# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/CrestMovingController.py
from __future__ import absolute_import
import logging, typing
from constants import CREST_MOVING_STATE
from items.vehicle_mechanics_types import VehicleMechanicKey, VehicleMechanicKeys
from vehicles.components.vehicle_component import VehicleDynamicComponent
from vehicles.mechanics.common import IMechanicComponent
from vehicles.mechanics.mechanic_states import IMechanicState, IMechanicStatesComponent, createMechanicStatesEvents
if typing.TYPE_CHECKING:
    from typing import Any
    from vehicles.mechanics.mechanic_states import IMechanicStatesEvents
_logger = logging.getLogger(__name__)

class CrestMovingState(typing.NamedTuple('CrestMovingState', (('state', CREST_MOVING_STATE),)), IMechanicState):

    @classmethod
    def fromComponentStatus(cls, status):
        return cls(CREST_MOVING_STATE(status))

    def isTransition(self, other):
        return self.state != other.state


class CrestMovingController(VehicleDynamicComponent, IMechanicComponent, IMechanicStatesComponent):
    DEFAULT_MODE_STATE = CrestMovingState(CREST_MOVING_STATE.STOPPED)

    def __init__(self):
        super(CrestMovingController, self).__init__()
        self.__statesEvents = createMechanicStatesEvents(self)
        self._initComponent()
        return

    @property
    def vehicleMechanicKey(self):
        return VehicleMechanicKeys.CREST_MOVING

    @property
    def statesEvents(self):
        return self.__statesEvents

    def getMechanicState(self):
        if self.state is not None:
            return CrestMovingState.fromComponentStatus(self.state)
        else:
            return self.DEFAULT_MODE_STATE

    def set_state(self, prevState=None):
        _logger.debug('set_state: prev=%s, current=%s', prevState, self.state)
        self._updateComponentAppearance()
        return

    def onDestroy(self):
        self.__statesEvents.destroy()
        super(CrestMovingController, self).onDestroy()
        return

    def _onAppearanceReady(self):
        super(CrestMovingController, self)._onAppearanceReady()
        self.__statesEvents.processStatePrepared()
        return

    def _onComponentAppearanceUpdate(self, **kwargs):
        super(CrestMovingController, self)._onComponentAppearanceUpdate(**kwargs)
        self.__statesEvents.updateMechanicState(self.getMechanicState())
        return
