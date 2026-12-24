# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/lootbox_system/base/intro_browser_view.py
from gui.Scaleform.daapi.view.lobby.shared.web_view import WebView
from gui.sounds.filters import switchHangarOverlaySoundFilter

class LootBoxSystemIntroBrowserView(WebView):

    def _populate(self):
        super(LootBoxSystemIntroBrowserView, self)._populate()
        switchHangarOverlaySoundFilter(on=True)
        return

    def _dispose(self):
        switchHangarOverlaySoundFilter(on=False)
        super(LootBoxSystemIntroBrowserView, self)._dispose()
        return
