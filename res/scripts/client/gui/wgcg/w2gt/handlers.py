# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/wgcg/w2gt/handlers.py
from gui.wgcg.base.handlers import RequestHandlers
from gui.wgcg.settings import WebRequestDataType

class W2gtRequestHandlers(RequestHandlers):

    def get(self):
        handlers = {(WebRequestDataType.W2GT_DATA): (self.__getTips)}
        return handlers

    def __getTips(self, ctx, callback):
        descriptor = 'w2gt'
        accessorMethod = 'get_w2gt_tips'
        return self._requester.doRequestEx(ctx, callback, (descriptor, accessorMethod), ctx.getHeaders(), ctx.getParams())
