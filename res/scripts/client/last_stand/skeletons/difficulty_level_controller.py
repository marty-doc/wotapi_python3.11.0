# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py
from __future__ import absolute_import
from skeletons.gui.game_control import IGameController
import typing
if typing.TYPE_CHECKING:
    from Event import Event
    from last_stand_common.last_stand_constants import QUEUE_TYPE
    from last_stand.gui.ls_gui_constants import DifficultyLevel
    from last_stand.gui.game_control.difficulty_level_controller import _Level

class IDifficultyLevelController(IGameController):
    onChangeDifficultyLevelStatus = None
    onChangeDifficultyLevel = None
    onLevelsInfoReady = None

    def selectLevel(self, level):
        raise NotImplementedError
        return

    def getSelectedLevel(self):
        raise NotImplementedError
        return

    def getCurrentQueueType(self):
        raise NotImplementedError
        return

    def getLevelsInfo(self):
        raise NotImplementedError
        return

    def getLevelInfo(self, levelNum):
        raise NotImplementedError
        return

    @staticmethod
    def getLastSelectedLevel():
        raise NotImplementedError
        return
