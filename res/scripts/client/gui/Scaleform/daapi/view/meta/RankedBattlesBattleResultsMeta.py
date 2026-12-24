# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/RankedBattlesBattleResultsMeta.py
from gui.Scaleform.framework.entities.View import View

class RankedBattlesBattleResultsMeta(View):

    def onClose(self):
        self._printOverrideError('onClose')
        return

    def onWidgetUpdate(self):
        self._printOverrideError('onWidgetUpdate')
        return

    def animationCheckBoxSelected(self, value):
        self._printOverrideError('animationCheckBoxSelected')
        return

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return
