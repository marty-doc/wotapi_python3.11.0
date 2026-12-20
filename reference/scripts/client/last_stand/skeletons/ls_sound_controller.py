# Embedded file name: last_stand/scripts/client/last_stand/skeletons/ls_sound_controller.py
from __future__ import absolute_import
from skeletons.gui.game_control import IGameController

class ILSSoundController(IGameController):

    def playSoundEvent(self, audioEvent):
        raise NotImplementedError