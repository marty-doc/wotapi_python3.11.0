# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/progressive_reward/progressive_award_sounds.py
import WWISE
from shared_utils import CONST_CONTAINER

class ProgressiveRewardSoundEvents(CONST_CONTAINER):
    PROGRESSIVE_REWARD_VIEW_GROUP = 'STATE_overlay_hangar_general'
    PROGRESSIVE_REWARD_VIEW_ENTER = 'STATE_overlay_hangar_general_on'
    PROGRESSIVE_REWARD_VIEW_EXIT = 'STATE_overlay_hangar_general_off'
    PROGRESSIVE_REWARD_AWARD_GROUP = 'STATE_overlay_hangar_general'
    PROGRESSIVE_REWARD_AWARD_ENTER = 'STATE_overlay_hangar_general_on'
    PROGRESSIVE_REWARD_AWARD_EXIT = 'STATE_overlay_hangar_general_off'


def setSoundState(groupName, stateName, eventName=None):
    playSound(eventName=eventName)
    WWISE.WW_setState(groupName, stateName)
    return


def playSound(eventName):
    if eventName:
        WWISE.WW_eventGlobal(eventName)
    return
