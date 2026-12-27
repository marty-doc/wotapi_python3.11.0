# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/scaleform/daapi/view/tooltips/tooltip_builders.py
from __future__ import absolute_import
from gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS import TOOLTIPS_CONSTANTS
from gui.shared.tooltips import vehicle
from gui.shared.tooltips.builders import DataBuilder
from one_time_gift.gui.gui_constants import TOOLTIP_CONSTANTS as _TOOLTIPS
from one_time_gift.gui.shared.tooltips.contexts import OneTimeGiftVehicleContext
__all__ = ('getTooltipBuilders', )

def getTooltipBuilders():
    return (
     DataBuilder(_TOOLTIPS.ONE_TIME_GIFT_VEHICLE_TOOLTIP, TOOLTIPS_CONSTANTS.VEHICLE_INFO_UI, vehicle.VehicleInfoTooltipData(OneTimeGiftVehicleContext())),)
