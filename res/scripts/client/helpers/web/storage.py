# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/helpers/web/storage.py


class IStorage(object):

    def close(self):
        raise NotImplementedError
        return

    def add(self, name, data, callback):
        raise NotImplementedError
        return

    def remove(self, name):
        raise NotImplementedError
        return

    def isStored(self, name):
        raise NotImplementedError
        return

    def getAll(self):
        raise NotImplementedError
        return
