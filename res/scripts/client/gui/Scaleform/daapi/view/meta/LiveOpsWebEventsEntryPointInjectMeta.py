# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/LiveOpsWebEventsEntryPointInjectMeta.py
from gui.Scaleform.framework.entities.inject_component_adaptor import InjectComponentAdaptor

class LiveOpsWebEventsEntryPointInjectMeta(InjectComponentAdaptor):

    def as_setIsSmallS(self, isSmall):
        if self._isDAAPIInited():
            return self.flashObject.as_setIsSmall(isSmall)
        return
