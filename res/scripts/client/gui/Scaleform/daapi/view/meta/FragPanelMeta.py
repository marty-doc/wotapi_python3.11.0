# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/FragPanelMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class FragPanelMeta(BaseDAAPIComponent):

    def as_setLeftFieldS(self, info):
        if self._isDAAPIInited():
            return self.flashObject.as_setLeftField(info)
        return

    def as_setRightFieldS(self, info):
        if self._isDAAPIInited():
            return self.flashObject.as_setRightField(info)
        return
