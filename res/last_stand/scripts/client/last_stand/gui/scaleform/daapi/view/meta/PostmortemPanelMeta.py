# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/PostmortemPanelMeta.py
from gui.Scaleform.daapi.view.battle.shared.postmortem_panel import PostmortemPanel

class PostmortemPanelMeta(PostmortemPanel):

    def as_setHintTitleS(self, value, isShadow=True):
        if self._isDAAPIInited():
            return self.flashObject.as_setHintTitle(value, isShadow)
        return

    def as_setHintDescrS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setHintDescr(value)
        return

    def as_showRespawnIconS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_showRespawnIcon(value)
        return

    def as_setCanExitS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setCanExit(value)
        return

    def as_showSpectatorPanelS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_showSpectatorPanel(value)
        return
