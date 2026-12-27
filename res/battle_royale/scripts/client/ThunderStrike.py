# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/ThunderStrike.py
from __future__ import absolute_import
import BigWorld
from Event import Event
from helpers.CallbackDelayer import CallbackDelayer
from debug_utils import LOG_DEBUG_DEV

class ThunderStrike(BigWorld.Entity, CallbackDelayer):

    def __init__(self):
        super(ThunderStrike, self).__init__()
        LOG_DEBUG_DEV('ArenaInfoThunderStrikeLauncher launched', self.position, self.equipmentID)
        self.onHit = Event()
        return

    def hitThunderStrike(self):
        LOG_DEBUG_DEV('hitThunderStrike')
        self.onHit()
        return
