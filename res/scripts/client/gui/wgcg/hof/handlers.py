# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/wgcg/hof/handlers.py
from gui.wgcg.base.handlers import RequestHandlers
from gui.wgcg.settings import WebRequestDataType

class HofRequestHandlers(RequestHandlers):

    def get(self):
        handlers = {(WebRequestDataType.HOF_USER_INFO): (self.__hofUserInfo), 
           (WebRequestDataType.HOF_USER_EXCLUDE): (self.__hofUserExclude), 
           (WebRequestDataType.HOF_USER_RESTORE): (self.__hofUserRestore)}
        return handlers

    def __hofUserInfo(self, ctx, callback):
        return self._requester.doRequestEx(ctx, callback, ('wgrms', 'hof_user_info'))

    def __hofUserExclude(self, ctx, callback):
        return self._requester.doRequestEx(ctx, callback, ('wgrms', 'hof_user_exclude'))

    def __hofUserRestore(self, ctx, callback):
        return self._requester.doRequestEx(ctx, callback, ('wgrms', 'hof_user_restore'))
