# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineDeploymentMapMeta.py
from frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta import FrontlineMinimapMeta

class FrontlineDeploymentMapMeta(FrontlineMinimapMeta):

    def as_setMapDimensionsS(self, widthPx, heightPx):
        if self._isDAAPIInited():
            return self.flashObject.as_setMapDimensions(widthPx, heightPx)
        return
