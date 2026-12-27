# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/controllers/spam_protection/spam_constants.py
from __future__ import absolute_import
from enum import IntEnum
DEFAULT_COOLDOWN = 1.0

class SpamEvents(IntEnum):
    FULLSCREEN_EFFECT = 1
    ALLY_HIT_MESSAGE = 2
    MARKERS_HIT_STATE = 3
    AUTO_SHOOT_TRACER_SOUND = 4


SPAM_COOLDOWNS = {(SpamEvents.FULLSCREEN_EFFECT): 1.0, 
   (SpamEvents.ALLY_HIT_MESSAGE): 3.0, 
   (SpamEvents.MARKERS_HIT_STATE): 1.0, 
   (SpamEvents.AUTO_SHOOT_TRACER_SOUND): 0.25}
