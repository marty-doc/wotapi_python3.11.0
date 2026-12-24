# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_browser_view.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.lobby.hangar.BrowserView import BrowserView
from gui.server_events.pm_constants import PERSONAL_MISSIONS_SOUND_SPACE, SOUNDS

class PersonalMissionsBrowserView(BrowserView):
    _BROWSER_SOUND_SPACE = PERSONAL_MISSIONS_SOUND_SPACE

    def _populate(self):
        super(PersonalMissionsBrowserView, self)._populate()
        self.soundManager.setRTPC(SOUNDS.RTCP_OVERLAY, SOUNDS.MAX_MISSIONS_ZOOM)
        return

    def _dispose(self):
        self.soundManager.setRTPC(SOUNDS.RTCP_OVERLAY, SOUNDS.MIN_MISSIONS_ZOOM)
        super(PersonalMissionsBrowserView, self)._dispose()
        return
