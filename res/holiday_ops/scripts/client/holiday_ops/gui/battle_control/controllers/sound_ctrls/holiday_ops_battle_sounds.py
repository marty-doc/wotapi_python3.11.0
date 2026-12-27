# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/battle_control/controllers/sound_ctrls/holiday_ops_battle_sounds.py
from __future__ import absolute_import
import WWISE
from gui.battle_control.controllers.sound_ctrls.common import SoundPlayersBattleController
from helpers import dependency
from holiday_ops.skeletons.game_control import IHolidayOpsController
HO_SOUND_REMAPPING = 'holidayOps'

class HolidayOpsSoundController(SoundPlayersBattleController):
    __hoController = dependency.descriptor(IHolidayOpsController)

    def __init__(self):
        super(HolidayOpsSoundController, self).__init__()
        self.__isNyEnabled = self.__hoController.isEnabled()
        return

    def startControl(self, *args):
        if self.__isNyEnabled:
            WWISE.activateRemapping(HO_SOUND_REMAPPING)
        super(HolidayOpsSoundController, self).startControl(*args)
        return

    def stopControl(self):
        if self.__isNyEnabled:
            WWISE.deactivateRemapping(HO_SOUND_REMAPPING)
        super(HolidayOpsSoundController, self).stopControl()
        return

    def _initializeSoundPlayers(self):
        return []
