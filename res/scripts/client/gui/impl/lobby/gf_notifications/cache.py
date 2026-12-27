# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/gf_notifications/cache.py
import typing
from wotdecorators import singleton

def getCache():
    return GFNotificationsCache


class IGFNotificationsCache(object):
    __slots__ = ('__data', )

    def setPayload(self, id, payload):
        raise NotImplementedError
        return

    def getPayload(self, id):
        raise NotImplementedError
        return

    def clear(self):
        raise NotImplementedError
        return


@singleton
class GFNotificationsCache(IGFNotificationsCache):

    def __init__(self):
        self.__data = {}
        return

    def setPayload(self, id, payload):
        self.__data[id] = payload
        return

    def getPayload(self, id):
        return self.__data.get(id, {})

    def clear(self):
        self.__data.clear()
        return
