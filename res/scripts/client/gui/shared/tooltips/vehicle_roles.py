# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/shared/tooltips/vehicle_roles.py
from __future__ import absolute_import
from gui.shared.tooltips import ToolTipBaseData
from gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS import TOOLTIPS_CONSTANTS
from gui.impl.backport.backport_tooltip import DecoratedTooltipWindow
from gui.impl.lobby.tooltips.vehicle_role_descr_view import VehicleRolesTooltipView

class VehicleRolesTooltipContentWindowData(ToolTipBaseData):

    def __init__(self, context):
        super(VehicleRolesTooltipContentWindowData, self).__init__(context, TOOLTIPS_CONSTANTS.VEHICLE_ROLES)
        return

    def getDisplayableData(self, vehicleCD, *args, **kwargs):
        return DecoratedTooltipWindow(VehicleRolesTooltipView(vehicleCD), useDecorator=False)
