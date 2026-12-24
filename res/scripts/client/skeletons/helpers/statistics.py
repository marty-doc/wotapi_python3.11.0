# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/helpers/statistics.py


class IStatisticsCollector(object):

    def init(self):
        raise NotImplementedError
        return

    def fini(self):
        raise NotImplementedError
        return

    def start(self):
        raise NotImplementedError
        return

    def stop(self):
        raise NotImplementedError
        return

    def reset(self):
        raise NotImplementedError
        return

    @property
    def update(self):
        raise NotImplementedError
        return

    def needCollectSystemData(self, value):
        raise NotImplementedError
        return

    def needCollectSessionData(self, value):
        raise NotImplementedError
        return

    def getStatistics(self, andStop=True):
        raise NotImplementedError
        return

    def getSessionData(self):
        raise NotImplementedError
        return

    def noteHangarLoadingState(self, state, initialState=False, showSummaryNow=False):
        raise NotImplementedError
        return

    def noteLastArenaData(self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod):
        raise NotImplementedError
        return
