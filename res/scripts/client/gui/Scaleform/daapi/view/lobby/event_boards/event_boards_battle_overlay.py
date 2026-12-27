# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_battle_overlay.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.meta.EventBoardsBattleOverlayMeta import EventBoardsBattleOverlayMeta
from gui.Scaleform.daapi.view.lobby.event_boards.event_summary import getSummaryInfoData

class EventBoardsBattleOverlay(EventBoardsBattleOverlayMeta):
    __opener = None

    def setOpener(self, view):
        self.__opener = view
        ctx = self.__opener.ctx
        eventData = self.__opener.eventData
        data = getSummaryInfoData(eventData, ctx.get('leaderboard'), ctx.get('excelItem'))
        self.as_setDataS(data.getHeader())
        self.as_setExperienceDataS(data.getExperienceBlock())
        self.as_setStatisticsDataS(data.getStatisticsBlock())
        if data.isTable():
            self.as_setTableHeaderDataS(data.getTableHeaderData())
            self.as_setTableDataS(data.getTableData())
        return
