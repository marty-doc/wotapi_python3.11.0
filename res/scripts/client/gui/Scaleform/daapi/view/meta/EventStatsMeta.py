# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/EventStatsMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class EventStatsMeta(BaseDAAPIComponent):

    def as_updatePlayerStatsS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updatePlayerStats(data)
        return

    def as_updateTitleS(self, title, desc):
        if self._isDAAPIInited():
            return self.flashObject.as_updateTitle(title, desc)
        return
