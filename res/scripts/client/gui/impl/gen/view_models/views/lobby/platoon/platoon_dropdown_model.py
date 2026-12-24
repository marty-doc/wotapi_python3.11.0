# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/platoon/platoon_dropdown_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.views.lobby.platoon.button_model import ButtonModel

class PlatoonDropdownModel(ViewModel):
    __slots__ = ('onOutsideClick', )

    def __init__(self, properties=10, commands=1):
        super(PlatoonDropdownModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def findPlatoon(self):
        return self._getViewModel(0)

    @staticmethod
    def getFindPlatoonType():
        return ButtonModel

    @property
    def createPlatoon(self):
        return self._getViewModel(1)

    @staticmethod
    def getCreatePlatoonType():
        return ButtonModel

    @property
    def createPlatoonForTwo(self):
        return self._getViewModel(2)

    @staticmethod
    def getCreatePlatoonForTwoType():
        return ButtonModel

    @property
    def createPlatoonForSeven(self):
        return self._getViewModel(3)

    @staticmethod
    def getCreatePlatoonForSevenType():
        return ButtonModel

    def getBattleType(self):
        return self._getString(4)

    def setBattleType(self, value):
        self._setString(4, value)
        return

    def getIsSettingsVisible(self):
        return self._getBool(5)

    def setIsSettingsVisible(self, value):
        self._setBool(5, value)
        return

    def getHasXpBonus(self):
        return self._getBool(6)

    def setHasXpBonus(self, value):
        self._setBool(6, value)
        return

    def getHasCreditsBonus(self):
        return self._getBool(7)

    def setHasCreditsBonus(self, value):
        self._setBool(7, value)
        return

    def getIsRibbonVisible(self):
        return self._getBool(8)

    def setIsRibbonVisible(self, value):
        self._setBool(8, value)
        return

    def getBackgroundImage(self):
        return self._getString(9)

    def setBackgroundImage(self, value):
        self._setString(9, value)
        return

    def _initialize(self):
        super(PlatoonDropdownModel, self)._initialize()
        self._addViewModelProperty('findPlatoon', ButtonModel())
        self._addViewModelProperty('createPlatoon', ButtonModel())
        self._addViewModelProperty('createPlatoonForTwo', ButtonModel())
        self._addViewModelProperty('createPlatoonForSeven', ButtonModel())
        self._addStringProperty('battleType', '')
        self._addBoolProperty('isSettingsVisible', False)
        self._addBoolProperty('hasXpBonus', False)
        self._addBoolProperty('hasCreditsBonus', False)
        self._addBoolProperty('isRibbonVisible', False)
        self._addStringProperty('backgroundImage', '')
        self.onOutsideClick = self._addCommand('onOutsideClick')
        return
