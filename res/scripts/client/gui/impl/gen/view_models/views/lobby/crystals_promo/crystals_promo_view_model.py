# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.crystals_promo.battle_type_model import BattleTypeModel

class CrystalsPromoViewModel(ViewModel):
    __slots__ = ('goToShop', )
    TANKS_TAB = 'tanksTab'
    INSTRUCTIONS_TAB = 'instructionsTab'
    EQUIPMENT_TAB = 'equipmentTab'

    def __init__(self, properties=7, commands=1):
        super(CrystalsPromoViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getSelectedTab(self):
        return self._getNumber(0)

    def setSelectedTab(self, value):
        self._setNumber(0, value)
        return

    def getInstructionPrice(self):
        return self._getString(1)

    def setInstructionPrice(self, value):
        self._setString(1, value)
        return

    def getVehiclePrice(self):
        return self._getString(2)

    def setVehiclePrice(self, value):
        self._setString(2, value)
        return

    def getEquipmentPrice(self):
        return self._getString(3)

    def setEquipmentPrice(self, value):
        self._setString(3, value)
        return

    def getSyncInitiator(self):
        return self._getBool(4)

    def setSyncInitiator(self, value):
        self._setBool(4, value)
        return

    def getIsChina(self):
        return self._getBool(5)

    def setIsChina(self, value):
        self._setBool(5, value)
        return

    def getBattleTypesByVehicle(self):
        return self._getArray(6)

    def setBattleTypesByVehicle(self, value):
        self._setArray(6, value)
        return

    @staticmethod
    def getBattleTypesByVehicleType():
        return BattleTypeModel

    def _initialize(self):
        super(CrystalsPromoViewModel, self)._initialize()
        self._addNumberProperty('selectedTab', 0)
        self._addStringProperty('instructionPrice', '')
        self._addStringProperty('vehiclePrice', '')
        self._addStringProperty('equipmentPrice', '')
        self._addBoolProperty('syncInitiator', False)
        self._addBoolProperty('isChina', False)
        self._addArrayProperty('battleTypesByVehicle', Array())
        self.goToShop = self._addCommand('goToShop')
        return
