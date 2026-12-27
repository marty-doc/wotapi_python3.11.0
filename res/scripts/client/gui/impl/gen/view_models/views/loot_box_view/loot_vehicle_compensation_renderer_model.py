# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/loot_box_view/loot_vehicle_compensation_renderer_model.py
from gui.impl.gen.view_models.views.loot_box_view.loot_compensation_renderer_model import LootCompensationRendererModel

class LootVehicleCompensationRendererModel(LootCompensationRendererModel):
    __slots__ = ()

    def __init__(self, properties=29, commands=0):
        super(LootVehicleCompensationRendererModel, self).__init__(properties=properties, commands=commands)
        return

    def getVehicleName(self):
        return self._getString(25)

    def setVehicleName(self, value):
        self._setString(25, value)
        return

    def getVehicleType(self):
        return self._getString(26)

    def setVehicleType(self, value):
        self._setString(26, value)
        return

    def getVehicleLvl(self):
        return self._getString(27)

    def setVehicleLvl(self, value):
        self._setString(27, value)
        return

    def getIsElite(self):
        return self._getBool(28)

    def setIsElite(self, value):
        self._setBool(28, value)
        return

    def _initialize(self):
        super(LootVehicleCompensationRendererModel, self)._initialize()
        self._addStringProperty('vehicleName', '')
        self._addStringProperty('vehicleType', '')
        self._addStringProperty('vehicleLvl', '')
        self._addBoolProperty('isElite', True)
        return
