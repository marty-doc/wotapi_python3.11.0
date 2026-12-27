# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/skeletons/story_mode_fading_controller.py
from __future__ import absolute_import
from skeletons.gui.game_control import IGameController

class IStoryModeFadingController(IGameController):

    def show(self, layerID):
        raise NotImplementedError
        return

    def hide(self, layerID):
        raise NotImplementedError
        return
