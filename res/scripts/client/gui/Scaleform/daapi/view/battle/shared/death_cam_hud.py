# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/shared/death_cam_hud.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.meta.DeathCamHudMeta import DeathCamHudMeta
from gui.shared import EVENT_BUS_SCOPE
from gui.shared.events import GameEvent, DeathCamEvent

class DeathCamHud(DeathCamHudMeta):

    def onAnimationFinished(self):
        self.fireEvent(GameEvent(DeathCamEvent.DEATH_CAM_HIDDEN), scope=EVENT_BUS_SCOPE.BATTLE)
        return
