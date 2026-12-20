# Embedded file name: story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/penetration_panel.py
from __future__ import absolute_import
from story_mode.gui.scaleform.daapi.view.meta.StoryModePenetrationPanelMeta import StoryModePenetrationPanelMeta

class StoryModePenetrationPanel(StoryModePenetrationPanelMeta):

    def setPenetration(self, penetrationType, isColorBlind):
        self.as_setPenetrationS(penetrationType, isColorBlind)