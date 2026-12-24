# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar/scripts/client/advent_calendar/gui/Scaleform/daapi/view/tooltips/lobby_builders.py
from __future__ import absolute_import
from advent_calendar.gui.Scaleform.daapi.view.tooltips.feature_tooltips import AdventCalendarNotRecruitedTooltipData, AdventCalendarCustomizationTooltipData
from gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS import TOOLTIPS_CONSTANTS
from gui.shared.tooltips import contexts
from gui.shared.tooltips.builders import DataBuilder
__all__ = ('getTooltipBuilders', )

def getTooltipBuilders():
    return (
     DataBuilder(TOOLTIPS_CONSTANTS.ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED, TOOLTIPS_CONSTANTS.BLOCKS_DEFAULT_UI, AdventCalendarNotRecruitedTooltipData(contexts.NotRecruitedTankmanContext())),
     DataBuilder(TOOLTIPS_CONSTANTS.ADVENT_CALENDAR_CUSTOMIZATION_ITEM, TOOLTIPS_CONSTANTS.TECH_CUSTOMIZATION_ITEM_UI, AdventCalendarCustomizationTooltipData(contexts.TechCustomizationContext())))
