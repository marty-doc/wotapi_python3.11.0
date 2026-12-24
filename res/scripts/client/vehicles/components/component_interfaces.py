# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/components/component_interfaces.py
from __future__ import absolute_import
from GenericComponents import COMPOSITION_ROOT_SLOT_NAME
from constants import DEFAULT_GUN_INSTALLATION_INDEX
from gui.shared.utils.decorators import ReprInjector
from items.components.gun_installation_components import GunInstallationSlot

@ReprInjector.simple(('getVehicleSlotName', 'slotName'))
class IVehicleSlotComponent(object):

    def getVehicleSlotName(self):
        return COMPOSITION_ROOT_SLOT_NAME


class IVehicleGunSlotComponent(IVehicleSlotComponent):

    def getGunInstallationIndex(self):
        return DEFAULT_GUN_INSTALLATION_INDEX

    def getVehicleSlotName(self):
        return GunInstallationSlot.getPartSlotNameByIndex(self.getGunInstallationIndex())
