# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/SpecBoostModeWidgetMeta.py
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class SpecBoostModeWidgetMeta(VehicleMechanicWidget):

    def as_setMechanicVariantS(self, name):
        if self._isDAAPIInited():
            return self.flashObject.as_setMechanicVariant(name)

    def as_setActiveProgressS(self, progress):
        if self._isDAAPIInited():
            return self.flashObject.as_setActiveProgress(progress)

    def as_setPreparingProgressS(self, progress):
        if self._isDAAPIInited():
            return self.flashObject.as_setPreparingProgress(progress)