# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/customization_levelup_model.py
from frameworks.wulf import ViewModel
from gui.impl.wrappers.user_list_model import UserListModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.levelup_price_model import LevelupPriceModel

class CustomizationLevelupModel(ViewModel):
    __slots__ = ('onLevelUp', )

    def __init__(self, properties=5, commands=1):
        super(CustomizationLevelupModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def price(self):
        return self._getViewModel(0)

    @staticmethod
    def getPriceType():
        return LevelupPriceModel

    def getObject(self):
        return self._getString(1)

    def setObject(self, value):
        self._setString(1, value)
        return

    def getTargetLevel(self):
        return self._getNumber(2)

    def setTargetLevel(self, value):
        self._setNumber(2, value)
        return

    def getIsEnoughToBuy(self):
        return self._getBool(3)

    def setIsEnoughToBuy(self, value):
        self._setBool(3, value)
        return

    def getIsTriggerHintAnimationShown(self):
        return self._getBool(4)

    def setIsTriggerHintAnimationShown(self, value):
        self._setBool(4, value)
        return

    def _initialize(self):
        super(CustomizationLevelupModel, self)._initialize()
        self._addViewModelProperty('price', UserListModel())
        self._addStringProperty('object', '')
        self._addNumberProperty('targetLevel', 0)
        self._addBoolProperty('isEnoughToBuy', True)
        self._addBoolProperty('isTriggerHintAnimationShown', False)
        self.onLevelUp = self._addCommand('onLevelUp')
        return
