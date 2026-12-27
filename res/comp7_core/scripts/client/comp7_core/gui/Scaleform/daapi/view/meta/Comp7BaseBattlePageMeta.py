# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/meta/Comp7BaseBattlePageMeta.py
from gui.Scaleform.daapi.view.battle.classic.page import ClassicPage

class Comp7BaseBattlePageMeta(ClassicPage):

    def showHelp(self):
        self._printOverrideError('showHelp')
        return

    def moveSpace(self, x, y, delta):
        self._printOverrideError('moveSpace')
        return

    def notifyCursorOver3dScene(self, isOver3dScene):
        self._printOverrideError('notifyCursorOver3dScene')
        return

    def notifyCursorDragging(self, isDragging):
        self._printOverrideError('notifyCursorDragging')
        return

    def as_updateVehicleStatusS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateVehicleStatus(data)
        return

    def as_onVehicleSelectionConfirmedS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_onVehicleSelectionConfirmed()
        return

    def as_onBattleStartedS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_onBattleStarted()
        return

    def as_onPrebattleInputStateLockedS(self, isStateLocked):
        if self._isDAAPIInited():
            return self.flashObject.as_onPrebattleInputStateLocked(isStateLocked)
        return
