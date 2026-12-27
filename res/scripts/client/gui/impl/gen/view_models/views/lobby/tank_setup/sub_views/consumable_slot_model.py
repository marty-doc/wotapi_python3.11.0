# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/consumable_slot_model.py
from gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model import BaseSlotModel

class ConsumableSlotModel(BaseSlotModel):
    __slots__ = ()

    def __init__(self, properties=25, commands=0):
        super(ConsumableSlotModel, self).__init__(properties=properties, commands=commands)
        return

    def getDescription(self):
        return self._getString(21)

    def setDescription(self, value):
        self._setString(21, value)
        return

    def getIsBuiltIn(self):
        return self._getBool(22)

    def setIsBuiltIn(self, value):
        self._setBool(22, value)
        return

    def getItemName(self):
        return self._getString(23)

    def setItemName(self, value):
        self._setString(23, value)
        return

    def getIsBuyMoreDisabled(self):
        return self._getBool(24)

    def setIsBuyMoreDisabled(self, value):
        self._setBool(24, value)
        return

    def _initialize(self):
        super(ConsumableSlotModel, self)._initialize()
        self._addStringProperty('description', '')
        self._addBoolProperty('isBuiltIn', False)
        self._addStringProperty('itemName', '')
        self._addBoolProperty('isBuyMoreDisabled', False)
        return
