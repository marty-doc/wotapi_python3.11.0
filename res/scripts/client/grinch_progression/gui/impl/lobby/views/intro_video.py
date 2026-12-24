# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/intro_video.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings, WindowFlags, WindowLayer, ViewModel
from gui.impl.pub import ViewImpl
from gui.impl.gen import R
from gui.impl.pub.lobby_window import LobbyWindow

class IntroVideoView(ViewImpl):

    def __init__(self, layoutID=R.views.grinch_progression.mono.lobby.intro_video(), *args, **kwargs):
        settings = ViewSettings(layoutID)
        settings.args = args
        settings.kwargs = kwargs
        settings.model = ViewModel()
        super(IntroVideoView, self).__init__(settings)
        return


class IntroVideoWindow(LobbyWindow):

    def __init__(self):
        super(IntroVideoWindow, self).__init__(wndFlags=WindowFlags.WINDOW | WindowFlags.WINDOW_FULLSCREEN, content=IntroVideoView(), layer=WindowLayer.OVERLAY)
        return
