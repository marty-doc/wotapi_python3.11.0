# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/framework/entities/abstract/AbstractTweenMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIModule import BaseDAAPIModule

class AbstractTweenMeta(BaseDAAPIModule):

    def initialiaze(self, props):
        self._printOverrideError('initialiaze')
        return

    def creatTweenPY(self, tween):
        self._printOverrideError('creatTweenPY')
        return

    def getPaused(self):
        self._printOverrideError('getPaused')
        return

    def setPaused(self, paused):
        self._printOverrideError('setPaused')
        return

    def getLoop(self):
        self._printOverrideError('getLoop')
        return

    def setLoop(self, loop):
        self._printOverrideError('setLoop')
        return

    def getDuration(self):
        self._printOverrideError('getDuration')
        return

    def setDuration(self, duration):
        self._printOverrideError('setDuration')
        return

    def getPosition(self):
        self._printOverrideError('getPosition')
        return

    def setPosition(self, position):
        self._printOverrideError('setPosition')
        return

    def getDelay(self):
        self._printOverrideError('getDelay')
        return

    def setDelay(self, delay):
        self._printOverrideError('setDelay')
        return

    def resetAnim(self):
        self._printOverrideError('resetAnim')
        return

    def getTweenIdx(self):
        self._printOverrideError('getTweenIdx')
        return

    def getIsComplete(self):
        self._printOverrideError('getIsComplete')
        return

    def postponedCheckState(self):
        self._printOverrideError('postponedCheckState')
        return

    def getTargetDisplayObjectS(self):
        if self._isDAAPIInited():
            return self.flashObject.getTargetDisplayObject()
        return

    def onAnimCompleteS(self):
        if self._isDAAPIInited():
            return self.flashObject.onAnimComplete()
        return

    def onAnimStartS(self):
        if self._isDAAPIInited():
            return self.flashObject.onAnimStart()
        return
