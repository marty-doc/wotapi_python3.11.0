# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/shared/gui_items/vehicle_mechanics/interfaces.py
from __future__ import absolute_import
import typing
from typing import Set, Optional
if typing.TYPE_CHECKING:
    from items.vehicle_mechanics_types import VehicleMechanicKey
    from items.vehicles import VehicleDescr
    VehicleModule = typing.TypeVar('VehicleModule')

class IMechanicFactory(object):

    @classmethod
    def getMechanics(cls, guiItem, vehDescr, mechanics=None, withOverrides=False):
        raise NotImplementedError
        return
