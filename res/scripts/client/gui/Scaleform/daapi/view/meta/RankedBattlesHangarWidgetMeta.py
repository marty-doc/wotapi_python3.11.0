# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/RankedBattlesHangarWidgetMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class RankedBattlesHangarWidgetMeta(BaseDAAPIComponent):

    def onWidgetClick(self):
        self._printOverrideError('onWidgetClick')
        return

    def onAnimationFinished(self):
        self._printOverrideError('onAnimationFinished')
        return

    def onSoundTrigger(self, triggerName):
        self._printOverrideError('onSoundTrigger')
        return

    def as_setDataS(self, states):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(states)
        return

    def as_setBonusBattlesLabelS(self, label):
        if self._isDAAPIInited():
            return self.flashObject.as_setBonusBattlesLabel(label)
        return
