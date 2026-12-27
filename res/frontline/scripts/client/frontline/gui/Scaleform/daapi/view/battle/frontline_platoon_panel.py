# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_platoon_panel.py
from __future__ import absolute_import
from frontline.gui.Scaleform.daapi.view.meta.FrontlinePlatoonPanelMeta import FrontlinePlatoonPanelMeta
from helpers import i18n
from gui.Scaleform.locale.EPIC_BATTLE import EPIC_BATTLE
_MAX_INVITES_DISPLAYED = 4

class FrontlinePlatoonPanel(FrontlinePlatoonPanelMeta):

    def _populate(self):
        super(FrontlinePlatoonPanel, self)._populate()
        self.as_setPlatoonTitleS(str(i18n.makeString(EPIC_BATTLE.SUPER_PLATOON_PANEL_TITLE)))
        self.as_setMaxDisplayedInviteMessagesS(_MAX_INVITES_DISPLAYED)
        return

    def _handleNextMode(self, _):
        return
