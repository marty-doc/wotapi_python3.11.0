# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/__init__.py


class INovelty(object):
    onUpdated = None

    def init(self):
        raise NotImplementedError
        return

    def fini(self):
        raise NotImplementedError
        return

    @property
    def showNovelty(self):
        raise NotImplementedError
        return

    @property
    def noveltyCount(self):
        raise NotImplementedError
        return

    def setAsSeen(self):
        raise NotImplementedError
        return
