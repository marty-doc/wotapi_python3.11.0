# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/prb_control/entities/base/requester.py


class IPrbListRequester(object):

    def start(self, callback):
        return

    def stop(self):
        return

    def request(self, ctx=None):
        return


class IUnitRequestProcessor(object):

    def init(self):
        return

    def fini(self):
        return

    def doRequest(self, ctx, methodName, *args, **kwargs):
        return

    def doRequestChain(self, ctx, chain):
        return

    def doRawRequest(self, methodName, *args, **kwargs):
        return
