# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/modules_model.py
from frameworks.wulf import Array, Map, ViewModel
from gui.impl.gen.view_models.views.lobby.vehicle_hub.research_item_display_model import ResearchItemDisplayModel
from gui.impl.gen.view_models.views.lobby.vehicle_hub.research_item_model import ResearchItemModel
from gui.impl.gen.view_models.views.lobby.vehicle_hub.views.sub_models.field_modification_model import FieldModificationModel

class ModulesModel(ViewModel):
    __slots__ = ('onVehicleChange', 'onInstallItem', 'onUnlockItem', 'onBuyAndInstallItem',
                 'onSellItem')

    def __init__(self, properties=4, commands=5):
        super(ModulesModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def fieldModificationModel(self):
        return self._getViewModel(0)

    @staticmethod
    def getFieldModificationModelType():
        return FieldModificationModel

    def getPrevResearchItems(self):
        return self._getArray(1)

    def setPrevResearchItems(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getPrevResearchItemsType():
        return ResearchItemDisplayModel

    def getCurrentResearchItems(self):
        return self._getArray(2)

    def setCurrentResearchItems(self, value):
        self._setArray(2, value)
        return

    @staticmethod
    def getCurrentResearchItemsType():
        return ResearchItemDisplayModel

    def getResearchItems(self):
        return self._getMap(3)

    def setResearchItems(self, value):
        self._setMap(3, value)
        return

    @staticmethod
    def getResearchItemsType():
        return (int, ResearchItemModel)

    def _initialize(self):
        super(ModulesModel, self)._initialize()
        self._addViewModelProperty('fieldModificationModel', FieldModificationModel())
        self._addArrayProperty('prevResearchItems', Array())
        self._addArrayProperty('currentResearchItems', Array())
        self._addMapProperty('researchItems', Map(int, ResearchItemModel))
        self.onVehicleChange = self._addCommand('onVehicleChange')
        self.onInstallItem = self._addCommand('onInstallItem')
        self.onUnlockItem = self._addCommand('onUnlockItem')
        self.onBuyAndInstallItem = self._addCommand('onBuyAndInstallItem')
        self.onSellItem = self._addCommand('onSellItem')
        return
