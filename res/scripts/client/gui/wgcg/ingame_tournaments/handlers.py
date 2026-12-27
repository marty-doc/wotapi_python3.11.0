# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/wgcg/ingame_tournaments/handlers.py
from gui.wgcg.base.handlers import RequestHandlers
from gui.wgcg.settings import WebRequestDataType

class IngameTournamentHandlers(RequestHandlers):

    def get(self):
        handlers = {(WebRequestDataType.INGAME_TOURNAMENT_GET_DATA): (self.__getTournamentData)}
        return handlers

    def __getTournamentData(self, ctx, callback):
        self._requester.doRequestEx(ctx, callback, ('tournaments', 'get_ingame_tournament'))
        return
