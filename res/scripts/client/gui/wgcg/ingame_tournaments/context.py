# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/wgcg/ingame_tournaments/context.py
from gui.wgcg.settings import WebRequestDataType
from gui.shared.utils.requesters import RequestCtx

class IngameTournamentGetDataCtx(RequestCtx):

    def getRequestType(self):
        return WebRequestDataType.INGAME_TOURNAMENT_GET_DATA

    def isAuthorizationRequired(self):
        return False

    def isClanSyncRequired(self):
        return False

    def isCaching(self):
        return False
