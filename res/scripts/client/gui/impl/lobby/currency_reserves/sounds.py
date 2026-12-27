# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/currency_reserves/sounds.py
from shared_utils import CONST_CONTAINER
from sound_gui_manager import CommonSoundSpaceSettings

class SOUNDS(CONST_CONTAINER):
    STATE = 'STATE_overlay_hangar_general'
    ENTER = 'STATE_overlay_hangar_general_on'
    EXIT = 'STATE_overlay_hangar_general_off'
    ENTER_EVENT = 'gui_reward_screen_general'


RESERVES_AWARD_SOUND_SPACE = CommonSoundSpaceSettings(name='reserves_award_view', entranceStates={(SOUNDS.STATE): (SOUNDS.ENTER)}, exitStates={(SOUNDS.STATE): (SOUNDS.EXIT)}, enterEvent=SOUNDS.ENTER_EVENT, persistentSounds=(), stoppableSounds=(), priorities=(), autoStart=True)
