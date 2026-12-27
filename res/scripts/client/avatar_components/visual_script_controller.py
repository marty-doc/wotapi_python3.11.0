# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/avatar_components/visual_script_controller.py
from __future__ import absolute_import
from future.moves import pickle
import VSE

class VisualScriptController(object):

    def __init__(self):
        self.__enabled = False
        return

    def onBecomePlayer(self):
        self.__enabled = True
        return

    def onBecomeNonPlayer(self):
        self.__enabled = False
        return

    def handleKey(self, isDown, key, mods):
        return

    def handleScriptEventFromServer(self, eventName, params, targetAspects, eventScope):
        if self.__enabled:
            if eventScope.startswith('ArenaT:') and self.arena is not None:
                eventScope = 'ArenaT:' + str(self.arena.arenaUniqueID)
            VSE.passEventToVisualScript(eventName, pickle.loads(params), targetAspects, eventScope)
        return
