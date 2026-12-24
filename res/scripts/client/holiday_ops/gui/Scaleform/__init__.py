# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/Scaleform/__init__.py
from __future__ import absolute_import
from gui.shared.system_factory import registerLobbyTooltipsBuilders, registerLifecycleHandledSubViews, registerScaleformLobbyPackages
from holiday_ops.gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS import TOOLTIPS_CONSTANTS as HO_TOOLTIPS
from holiday_ops.gui.ho_constants import VIEW_ALIAS

def registerHolidayOpsScaleform():
    registerLobbyTooltipsBuilders([
     (
      'holiday_ops.gui.Scaleform.daapi.view.tooltips.ho_lobby_builders', HO_TOOLTIPS.HO_COMMON_SET),
     (
      'holiday_ops.gui.Scaleform.daapi.view.tooltips.tankman_builders', HO_TOOLTIPS.TANKMAN_SET)])
    registerScaleformLobbyPackages(('holiday_ops.gui.impl.lobby', 'holiday_ops.gui.Scaleform.daapi.view.lobby'))
    registerLifecycleHandledSubViews([VIEW_ALIAS.HOLIDAY_OPS])
    return
