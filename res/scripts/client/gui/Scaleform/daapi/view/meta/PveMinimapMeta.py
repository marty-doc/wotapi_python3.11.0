# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PveMinimapMeta.py
from gui.Scaleform.daapi.view.battle.classic.minimap import ClassicMinimapComponent

class PveMinimapMeta(ClassicMinimapComponent):

    def as_setShorcutLabelS(self, label):
        if self._isDAAPIInited():
            return self.flashObject.as_setShorcutLabel(label)
        return

    def as_showGridS(self, show):
        if self._isDAAPIInited():
            return self.flashObject.as_showGrid(show)
        return

    def as_setGridS(self, rows, columns):
        if self._isDAAPIInited():
            return self.flashObject.as_setGrid(rows, columns)
        return
