# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/controllers/spam_protection/cooldown_manager.py
from __future__ import absolute_import
import typing, BigWorld
from gui.battle_control.controllers.spam_protection.spam_constants import DEFAULT_COOLDOWN

class SpamCooldownManager(object):

    def __init__(self):
        self.__cooldowns = {}
        return

    def destroy(self):
        self.__cooldowns.clear()
        return

    def isInProcess(self, eventKey):
        if eventKey in self.__cooldowns:
            return self.__cooldowns[eventKey] > BigWorld.time()
        return False

    def process(self, eventKey, coolDown=None):
        coolDown = coolDown or DEFAULT_COOLDOWN
        self.__cooldowns[eventKey] = BigWorld.time() + coolDown
        return
