# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_core/scripts/client/comp7_core/gui/battle_control/interfaces.py
from __future__ import absolute_import
from gui.battle_control.arena_info.interfaces import IArenaLoadController

class IComp7VOIPController(IArenaLoadController):
    __slots__ = ()

    @property
    def isVoipSupported(self):
        raise NotImplementedError
        return

    @property
    def isVoipEnabled(self):
        raise NotImplementedError
        return

    @property
    def isTeamChannelAvailable(self):
        raise NotImplementedError
        return

    @property
    def isJoined(self):
        raise NotImplementedError
        return

    @property
    def isTeamVoipEnabled(self):
        raise NotImplementedError
        return

    def toggleChannelConnection(self):
        raise NotImplementedError
        return
