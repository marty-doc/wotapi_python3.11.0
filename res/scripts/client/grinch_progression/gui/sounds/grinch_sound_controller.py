# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/client/grinch_progression/gui/sounds/grinch_sound_controller.py
from __future__ import absolute_import
import WWISE
from grinch_progression.skeletons.grinch_sound_controller import IGrinchSoundController
GRINCH_SOUND_REMAPPING = 'grinch_remapping'

class GrinchSoundController(IGrinchSoundController):

    def __init__(self):
        super(GrinchSoundController, self).__init__()
        self.__isRemappingActive = False
        return

    def onAccountBecomePlayer(self):
        if not self.__isRemappingActive:
            self.__isRemappingActive = True
            WWISE.activateRemapping(GRINCH_SOUND_REMAPPING)
        return
