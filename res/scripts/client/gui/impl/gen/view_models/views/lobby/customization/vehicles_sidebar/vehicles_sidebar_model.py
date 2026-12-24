# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/customization/vehicles_sidebar/vehicles_sidebar_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.customization.vehicles_sidebar.vehicles_sidebar_item_model import VehiclesSidebarItemModel

class VehiclesSidebarModel(ViewModel):
    __slots__ = ('onClose', )

    def __init__(self, properties=1, commands=1):
        super(VehiclesSidebarModel, self).__init__(properties=properties, commands=commands)
        return

    def getVehiclesSelection(self):
        return self._getArray(0)

    def setVehiclesSelection(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getVehiclesSelectionType():
        return VehiclesSidebarItemModel

    def _initialize(self):
        super(VehiclesSidebarModel, self)._initialize()
        self._addArrayProperty('vehiclesSelection', Array())
        self.onClose = self._addCommand('onClose')
        return
