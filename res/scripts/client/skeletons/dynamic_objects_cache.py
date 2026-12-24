# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/dynamic_objects_cache.py


class IBattleDynamicObjectsCache(object):

    def getConfig(self, arenaType):
        raise NotImplementedError
        return

    def getFeaturesConfig(self, feature):
        raise NotImplementedError
        return

    def load(self, arenaType):
        raise NotImplementedError
        return

    def unload(self, arenaType):
        raise NotImplementedError
        return
