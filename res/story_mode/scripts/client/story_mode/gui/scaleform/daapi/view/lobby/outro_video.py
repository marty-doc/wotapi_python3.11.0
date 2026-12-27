# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/outro_video.py
from __future__ import absolute_import
import typing
from story_mode.gui.scaleform.daapi.view.common.base_video import BaseVideo
from story_mode.gui.scaleform.daapi.view.model.video_settings_model import getOutroVideoSettings
from story_mode.uilogging.story_mode.loggers import OutroVideoLogger

class OutroVideo(BaseVideo):

    def __init__(self, ctx):
        super(OutroVideo, self).__init__(ctx)
        self._arenaUniqueID = ctx.get('arenaUniqueID')
        return

    def onVideoComplete(self):
        super(OutroVideo, self).onVideoComplete()
        self._storyModeCtrl.onOutroVideoComplete(self._arenaUniqueID)
        return

    def _populate(self):
        super(OutroVideo, self)._populate()
        self.as_loadedS()
        return

    def _getSettings(self):
        return getOutroVideoSettings()

    def _getLogger(self):
        return OutroVideoLogger()

    def _getLoadingImage(self):
        return ''
