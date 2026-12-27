# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineOverviewMapScreenMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class FrontlineOverviewMapScreenMeta(BaseDAAPIComponent):

    def as_setKeyBindingsS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setKeyBindings(data)
        return

    def as_updateLaneButtonNamesS(self, west, center, east):
        if self._isDAAPIInited():
            return self.flashObject.as_updateLaneButtonNames(west, center, east)
        return
