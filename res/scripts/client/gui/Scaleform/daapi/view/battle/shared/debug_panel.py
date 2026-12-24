# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/shared/debug_panel.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.meta.DebugPanelMeta import DebugPanelMeta
from gui.battle_control.controllers.debug_ctrl import IDebugPanel

class DebugPanel(DebugPanelMeta, IDebugPanel):

    def __init__(self):
        super(DebugPanel, self).__init__()
        self._fps = 0
        self._ping = 0
        self._isLaggingNow = False
        return

    def updateDebugInfo(self, ping, fps, isLaggingNow, fpsReplay):
        if fpsReplay > 0:
            fps = ('{0}({1})').format(fpsReplay, fps)
        else:
            fps = str(fps)
        if self._isLaggingNow != isLaggingNow:
            self.as_updatePingFPSLagInfoS(ping, fps, isLaggingNow)
        else:
            self.as_updatePingFPSInfoS(ping, fps)
        self._ping, self._fps, self._isLaggingNow = ping, fps, isLaggingNow
        return
