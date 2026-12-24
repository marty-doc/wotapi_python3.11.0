# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/avatar_components/triggers_controller.py
from __future__ import absolute_import
import Event

class TriggersController(object):

    def __init__(self):
        self.__enabled = False
        self.onTrigger = Event.Event()
        return

    def onBecomePlayer(self):
        self.__enabled = True
        return

    def onBecomeNonPlayer(self):
        self.__enabled = False
        return

    def externalTrigger(self, eventId, extra):
        if not self.__enabled:
            return
        self.onTrigger(eventId, extra)
        return

    def handleKey(self, isDown, key, mods):
        return
