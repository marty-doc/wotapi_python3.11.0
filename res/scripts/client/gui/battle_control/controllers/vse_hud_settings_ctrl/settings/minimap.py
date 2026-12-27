# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/minimap.py
from __future__ import absolute_import
from gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models import BaseClientModel

class MinimapClientModel(BaseClientModel):
    __slots__ = ('showGrid', 'minimumAnimationDuration', 'maximumAnimationDuration',
                 'animationDurationPerMeter', 'minimumAnimationDistance', 'canToggleFullMap')

    def __init__(self, showGrid, canToggleFullMap, minimumAnimationDuration, maximumAnimationDuration, animationDurationPerMeter, minimumAnimationDistance):
        super(MinimapClientModel, self).__init__()
        self.showGrid = showGrid
        self.canToggleFullMap = canToggleFullMap
        self.minimumAnimationDuration = minimumAnimationDuration
        self.maximumAnimationDuration = maximumAnimationDuration
        self.animationDurationPerMeter = animationDurationPerMeter
        self.minimumAnimationDistance = minimumAnimationDistance
        return

    def __repr__(self):
        return ('<MinimapClientModel>: showGrid=%s, minimumAnimationDuration=%s, maximumAnimationDuration=%s, ' + 'animationDurationPerMeter=%s, minimumAnimationDistance=%s, canToggleFullMap=%s') % (
         self.showGrid,
         self.minimumAnimationDuration,
         self.maximumAnimationDuration,
         self.animationDurationPerMeter,
         self.minimumAnimationDistance,
         self.canToggleFullMap)
