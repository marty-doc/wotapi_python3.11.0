# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlinePlatoonPanelMeta.py
from gui.Scaleform.daapi.view.battle.classic.players_panel import PlayersPanel

class FrontlinePlatoonPanelMeta(PlayersPanel):

    def as_setPlatoonTitleS(self, title):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlatoonTitle(title)
        return

    def as_setMaxDisplayedInviteMessagesS(self, maxInvites):
        if self._isDAAPIInited():
            return self.flashObject.as_setMaxDisplayedInviteMessages(maxInvites)
        return
