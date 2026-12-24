# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/VehModulesConfiguratorCmpMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class VehModulesConfiguratorCmpMeta(BaseDAAPIComponent):

    def onClick(self, intCD, columnIdx, moduleIdx):
        self._printOverrideError('onClick')
        return

    def as_setItemsS(self, items):
        if self._isDAAPIInited():
            return self.flashObject.as_setItems(items)
        return

    def as_updateItemsS(self, items):
        if self._isDAAPIInited():
            return self.flashObject.as_updateItems(items)
        return
