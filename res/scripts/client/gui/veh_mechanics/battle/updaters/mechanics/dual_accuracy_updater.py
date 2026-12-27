# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/veh_mechanics/battle/updaters/mechanics/dual_accuracy_updater.py
from __future__ import absolute_import
import typing
from events_handler import eventHandler
from gui.veh_mechanics.battle.updaters.mechanics.mechanics_common import VehicleMechanicUpdater
from items.vehicle_mechanics_types import VehicleMechanicKeys
if typing.TYPE_CHECKING:
    from DualAccuracy import DualAccuracy

class IDualAccuracyView(object):

    def setDualAccuracyState(self, isActive):
        raise NotImplementedError
        return


class DualAccuracyUpdater(VehicleMechanicUpdater):

    def __init__(self, view):
        super(DualAccuracyUpdater, self).__init__(VehicleMechanicKeys.DUAL_ACCURACY, view)
        self.__dualAccuracyComponent = None
        return

    @eventHandler
    def onMechanicComponentCatching(self, component):
        self.__dualAccuracyComponent = component
        component.onSetDualAccState += self.__onSetDualAccState
        self.__onSetDualAccState(component.isActive())
        return

    @eventHandler
    def onMechanicComponentReleasing(self, component):
        component.onSetDualAccState -= self.__onSetDualAccState
        self.__dualAccuracyComponent = None
        return

    def destroy(self):
        self.__dualAccuracyComponent = None
        super(DualAccuracyUpdater, self).destroy()
        return

    def __onSetDualAccState(self, isActive):
        self.view.setDualAccuracyState(isActive)
        return
