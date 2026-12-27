# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar/scripts/client/advent_calendar/gui/Scaleform/__init__.py
from __future__ import absolute_import
from gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS import TOOLTIPS_CONSTANTS as _TOOLTIPS
from gui.shared.system_factory import registerLobbyTooltipsBuilders

def registerAdventCalendarScaleform():
    registerLobbyTooltipsBuilders([
     (
      'advent_calendar.gui.Scaleform.daapi.view.tooltips.lobby_builders', _TOOLTIPS.ADVENT_CALENDAR_SET)])
    return
