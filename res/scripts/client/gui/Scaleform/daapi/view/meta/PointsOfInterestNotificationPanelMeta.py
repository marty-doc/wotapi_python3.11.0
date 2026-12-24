# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/PointsOfInterestNotificationPanelMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class PointsOfInterestNotificationPanelMeta(BaseDAAPIComponent):

    def as_addPoiStatusS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_addPoiStatus(data)
        return

    def as_updatePoiStatusS(self, id, status, isAlly):
        if self._isDAAPIInited():
            return self.flashObject.as_updatePoiStatus(id, status, isAlly)
        return

    def as_updatePoiProgressS(self, id, progress):
        if self._isDAAPIInited():
            return self.flashObject.as_updatePoiProgress(id, progress)
        return

    def as_addNotificationS(self, id, isAlly, message):
        if self._isDAAPIInited():
            return self.flashObject.as_addNotification(id, isAlly, message)
        return

    def as_setReplaySpeedS(self, value=1):
        if self._isDAAPIInited():
            return self.flashObject.as_setReplaySpeed(value)
        return
