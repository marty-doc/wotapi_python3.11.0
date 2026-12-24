# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py
from __future__ import absolute_import
import typing
from skeletons.gui.game_control import IGameController
if typing.TYPE_CHECKING:
    from Event import Event

class IComp7LightProgressionController(IGameController):
    onProgressPointsUpdated = None
    onSettingsChanged = None

    @property
    def isEnabled(self):
        raise NotImplementedError
        return

    @property
    def isFinished(self):
        raise NotImplementedError
        return

    @property
    def progressionToken(self):
        raise NotImplementedError
        return

    def init(self):
        raise NotImplementedError
        return

    def fini(self):
        raise NotImplementedError
        return

    def setSettings(self, settings):
        raise NotImplementedError
        return

    def saveCurPoints(self):
        raise NotImplementedError
        return

    def getPrevPoints(self):
        raise NotImplementedError
        return

    def getCurPoints(self):
        raise NotImplementedError
        return

    def getCurrentStageData(self):
        raise NotImplementedError
        return

    def getProgressionLevelsData(self):
        raise NotImplementedError
        return

    def getProgessionPointsData(self):
        raise NotImplementedError
        return

    def getProgressionData(self):
        raise NotImplementedError
        return
