# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_card_model import ModeSelectorCardModel

class ModeSelectorModel(ViewModel):
    __slots__ = ('onItemClicked', 'onShowMapSelectionClicked', 'onShowWidgetsClicked',
                 'onInfoClicked')

    def __init__(self, properties=5, commands=4):
        super(ModeSelectorModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsContentVisible(self):
        return self._getBool(0)

    def setIsContentVisible(self, value):
        self._setBool(0, value)
        return

    def getIsMapSelectionVisible(self):
        return self._getBool(1)

    def setIsMapSelectionVisible(self, value):
        self._setBool(1, value)
        return

    def getIsMapSelectionEnabled(self):
        return self._getBool(2)

    def setIsMapSelectionEnabled(self, value):
        self._setBool(2, value)
        return

    def getAreWidgetsVisible(self):
        return self._getBool(3)

    def setAreWidgetsVisible(self, value):
        self._setBool(3, value)
        return

    def getCardList(self):
        return self._getArray(4)

    def setCardList(self, value):
        self._setArray(4, value)
        return

    @staticmethod
    def getCardListType():
        return ModeSelectorCardModel

    def _initialize(self):
        super(ModeSelectorModel, self)._initialize()
        self._addBoolProperty('isContentVisible', True)
        self._addBoolProperty('isMapSelectionVisible', False)
        self._addBoolProperty('isMapSelectionEnabled', False)
        self._addBoolProperty('areWidgetsVisible', False)
        self._addArrayProperty('cardList', Array())
        self.onItemClicked = self._addCommand('onItemClicked')
        self.onShowMapSelectionClicked = self._addCommand('onShowMapSelectionClicked')
        self.onShowWidgetsClicked = self._addCommand('onShowWidgetsClicked')
        self.onInfoClicked = self._addCommand('onInfoClicked')
        return
