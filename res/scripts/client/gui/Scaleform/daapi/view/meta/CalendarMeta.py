# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/CalendarMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class CalendarMeta(BaseDAAPIComponent):

    def onMonthChanged(self, rawDate):
        self._printOverrideError('onMonthChanged')
        return

    def onDateSelected(self, rawDate):
        self._printOverrideError('onDateSelected')
        return

    def formatYMHeader(self, rawDate):
        self._printOverrideError('formatYMHeader')
        return

    def as_openMonthS(self, rawDate):
        if self._isDAAPIInited():
            return self.flashObject.as_openMonth(rawDate)
        return

    def as_selectDateS(self, rawDate):
        if self._isDAAPIInited():
            return self.flashObject.as_selectDate(rawDate)
        return

    def as_setMinAvailableDateS(self, rawDate):
        if self._isDAAPIInited():
            return self.flashObject.as_setMinAvailableDate(rawDate)
        return

    def as_setMaxAvailableDateS(self, rawDate):
        if self._isDAAPIInited():
            return self.flashObject.as_setMaxAvailableDate(rawDate)
        return

    def as_setHighlightedDaysS(self, hightlightedTimestamps):
        if self._isDAAPIInited():
            return self.flashObject.as_setHighlightedDays(hightlightedTimestamps)
        return

    def as_setDayTooltipTypeS(self, tooltipType):
        if self._isDAAPIInited():
            return self.flashObject.as_setDayTooltipType(tooltipType)
        return
