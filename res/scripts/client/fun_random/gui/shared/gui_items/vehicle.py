# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/shared/gui_items/vehicle.py
from __future__ import absolute_import
import typing
from fun_random.gui.fun_gui_constants import VEHICLE_TAGS
from gui.shared.gui_items import checkForTags
from gui.shared.utils.requesters import REQ_CRITERIA
if typing.TYPE_CHECKING:
    from gui.shared.gui_items.Vehicle import Vehicle

def isOnlyFunRandomVehicle(vehicle):
    return checkForTags(vehicle.tags, VEHICLE_TAGS.FUN_RANDOM)


ONLY_FUN_RANDOM_VEHICLE_CRITERIA = REQ_CRITERIA.CUSTOM(isOnlyFunRandomVehicle)
