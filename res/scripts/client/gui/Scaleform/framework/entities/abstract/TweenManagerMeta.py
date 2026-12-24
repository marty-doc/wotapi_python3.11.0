# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/framework/entities/abstract/TweenManagerMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class TweenManagerMeta(BaseDAAPIComponent):

    def createTween(self, tween):
        self._printOverrideError('createTween')
        return

    def disposeTween(self, tween):
        self._printOverrideError('disposeTween')
        return

    def disposeAll(self):
        self._printOverrideError('disposeAll')
        return

    def as_setDataFromXmlS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setDataFromXml(data)
        return
