# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/prb_control/storages/tournament_storage.py
from gui.prb_control.storages.local_storage import LocalStorage

class TournamentStorage(LocalStorage):
    __slots__ = ('_animationIdx', )

    def __init__(self):
        super(TournamentStorage, self).__init__()
        self._animationIdx = 0
        return

    def fini(self):
        super(TournamentStorage, self).fini()
        self.clear()
        return

    def clear(self):
        super(TournamentStorage, self).clear()
        self._animationIdx = 0
        return

    def suspend(self):
        super(TournamentStorage, self).suspend()
        self._animationIdx = 0
        return

    def setActiveAnimationIdx(self, animIdx):
        self._animationIdx = animIdx
        return

    def getActiveAnimationIdx(self):
        return self._animationIdx
