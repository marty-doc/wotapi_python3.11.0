# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/map_activities.py


class IMapActivities(object):
    __slots__ = ()

    def start(self, name, targetTime):
        raise NotImplementedError
        return

    def stop(self):
        raise NotImplementedError
        return

    def generateOfflineActivities(self, spacePath, usePossibility=True):
        raise NotImplementedError
        return

    def setPauseVisuals(self, isPause):
        raise NotImplementedError
        return
