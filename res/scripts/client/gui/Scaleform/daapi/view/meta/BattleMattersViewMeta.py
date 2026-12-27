# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BattleMattersViewMeta.py
from gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta import MissionsViewBaseMeta

class BattleMattersViewMeta(MissionsViewBaseMeta):

    def as_showViewS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_showView()
        return

    def as_hideViewS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_hideView()
        return

    def as_setPlaceIdS(self, placeId):
        if self._isDAAPIInited():
            return self.flashObject.as_setPlaceId(placeId)
        return
