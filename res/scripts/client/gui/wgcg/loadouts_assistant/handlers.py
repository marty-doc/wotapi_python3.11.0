# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/wgcg/loadouts_assistant/handlers.py
from typing import Callable
from gui.wgcg.base.handlers import RequestHandlers
from gui.wgcg.loadouts_assistant.context import LoadoutsAssistantCtx
from gui.wgcg.settings import WebRequestDataType

class LoadoutsAssistantRequestHandlers(RequestHandlers):

    def get(self):
        handlers = {(WebRequestDataType.WOTLDA_GET_LOADOUTS): (self.__getLoadouts)}
        return handlers

    def __getLoadouts(self, ctx, callback):
        return self._requester.doRequestEx(ctx, callback, ('loadouts_assistant', 'get_loadouts'), ctx.getClientCacheUpdatedAt(), ctx.getLoadoutTypes())
