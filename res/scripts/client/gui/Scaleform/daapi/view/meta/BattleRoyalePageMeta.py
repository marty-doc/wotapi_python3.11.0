# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BattleRoyalePageMeta.py
from gui.Scaleform.daapi.view.battle.classic.page import ClassicPage

class BattleRoyalePageMeta(ClassicPage):

    def as_updateDamageScreenS(self, isVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_updateDamageScreen(isVisible)
        return

    def as_setCrosshairModeS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setCrosshairMode(value)
        return
