# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/BattleVehicleConfiguratorMeta.py
from gui.Scaleform.framework.entities.View import View

class BattleVehicleConfiguratorMeta(View):

    def onModuleMouseOver(self, intCD):
        self._printOverrideError('onModuleMouseOver')
        return

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)
        return

    def as_setVisibleS(self, isVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_setVisible(isVisible)
        return

    def as_updateModuleInfoPanelS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateModuleInfoPanel(data)
        return

    def as_updateChoiceInfoPanelS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateChoiceInfoPanel(data)
        return
