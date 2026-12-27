# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/web/web_client_api/platform/base.py


class IPlatformWebApi(object):

    def getType(self):
        raise NotImplementedError
        return

    def isInited(self):
        raise NotImplementedError
        return

    def isConnected(self):
        raise NotImplementedError
        return
