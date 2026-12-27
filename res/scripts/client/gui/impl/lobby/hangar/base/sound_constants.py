# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/hangar/base/sound_constants.py
from __future__ import absolute_import
from enum import Enum

class HangarSoundStates(Enum):
    PLACE = 'STATE_hangar_place'
    SPACE = 'STATE_hangar_space'
    PLACE_GARAGE = 'STATE_hangar_place_garage'
    ALL_VEHICLES_ON = 'STATE_hangar_space_on'
    ALL_VEHICLES_OFF = 'STATE_hangar_space_off'
