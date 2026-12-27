# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/parts/guns/common/guns_interfaces.py
from __future__ import absolute_import
import typing
from events_containers.common.containers import IClientEventsContainer, IClientEventsContainerListener
from vehicles.components.component_interfaces import IVehicleGunSlotComponent

class IGunComponent(IVehicleGunSlotComponent):

    @property
    def shootingEvents(self):
        raise NotImplementedError
        return


class IGunShootingEventsLogic(object):
    onAppearanceReady = None
    onDiscreteShot = None
    onMultiShot = None

    def processAppearanceReady(self):
        raise NotImplementedError
        return

    def processAppearanceReset(self):
        raise NotImplementedError
        return

    def processDiscreteShot(self, gunIndex):
        raise NotImplementedError
        return

    def processMultiShot(self, gunIndexes):
        raise NotImplementedError
        return


class IGunShootingEvents(IClientEventsContainer, IGunShootingEventsLogic):
    pass


class IGunShootingListenerLogic(object):

    def onAppearanceReady(self):
        return

    def onDiscreteShot(self, gunIndex):
        return

    def onMultiShot(self, gunIndexes):
        return


class IGunShootingListener(IClientEventsContainerListener, IGunShootingListenerLogic):
    pass
