# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/skeletons/ls_story_point_controller.py
from __future__ import absolute_import
from skeletons.gui.game_control import IGameController

class ILSStoryPointController(IGameController):
    FIRST_STORY_POINT_INDEX = None
    onStoryPointStatusUpdated = None

    @property
    def selectedStoryPointID(self):
        raise NotImplementedError
        return

    @selectedStoryPointID.setter
    def selectedStoryPointID(self, artefactID):
        raise NotImplementedError
        return

    @property
    def storyPoints(self):
        raise NotImplementedError
        return

    def getIndex(self, storyPointID):
        raise NotImplementedError
        return

    def getStoryPointIDByIndex(self, index):
        raise NotImplementedError
        return

    def getStoryPointsCount(self):
        raise NotImplementedError
        return

    def isStoryPointReceived(self, storyPointID):
        raise NotImplementedError
        return
