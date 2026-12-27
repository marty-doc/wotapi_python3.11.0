# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/BattleXP.py
from __future__ import absolute_import
import BigWorld

class BattleXP(BigWorld.DynamicScriptComponent):

    def onEnterWorld(self, *args):
        return

    def onLeaveWorld(self, *args):
        return

    def set_battleXP(self, _=None):
        if self.battleXP < 0:
            return
        else:
            ctrl = self.entity.guiSessionProvider.dynamic.progression
            if ctrl is not None:
                ctrl.updateXP(self.battleXP, self.entity.id)
            return

    def set_battleXpLvlData(self, _=None):
        return
