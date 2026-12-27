# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/vehicle_appearance_cache.py


class IAppearanceCache(object):

    def getAppearance(self, vId, vInfo, callback=None, strCD=None, needLoad=True):
        raise NotImplementedError
        return

    def removeAppearance(self, vId, strCD=None):
        raise NotImplementedError
        return

    def stopLoading(self, vId, strCD=None):
        raise NotImplementedError
        return

    def loadResources(self, compactDescr, prereqs):
        raise NotImplementedError
        return

    def unloadResources(self, compactDescr):
        raise NotImplementedError
        return

    def clear(self):
        raise NotImplementedError
        return
