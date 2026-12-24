# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/ArenaObserverInfo.py
from __future__ import absolute_import
import BigWorld
from debug_utils import LOG_DEBUG_DEV
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider

class ArenaObserverInfo(BigWorld.Entity):
    sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def onEnterWorld(self, prereqs):
        BigWorld.player().arena.registerArenaObserverInfo(self)
        return

    def onLeaveWorld(self):
        BigWorld.player().arena.unregisterArenaObserverInfo(self)
        return

    def onDynamicComponentCreated(self, component):
        LOG_DEBUG_DEV('Component created', component)
        return
