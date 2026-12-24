# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_browser_overlay.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.lobby.event_boards.browser_in_view_component import BrowserInViewComponent

class EventBoardsBrowserOverlay(BrowserInViewComponent):

    def setOpener(self, view):
        self.setUrl(view.ctx.get('url'))
        self.as_setTitleS(view.ctx.get('title'))
        return
