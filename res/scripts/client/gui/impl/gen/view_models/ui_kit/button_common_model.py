# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/ui_kit/button_common_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R
from gui.impl.gen.view_models.ui_kit.counter_model import CounterModel

class ButtonCommonModel(ViewModel):
    __slots__ = ('onClicked', 'onSelected')

    def __init__(self, properties=6, commands=2):
        super(ButtonCommonModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def Counter(self):
        return self._getViewModel(0)

    @staticmethod
    def getCounterType():
        return CounterModel

    def getLabel(self):
        return self._getResource(1)

    def setLabel(self, value):
        self._setResource(1, value)
        return

    def getLabelString(self):
        return self._getString(2)

    def setLabelString(self, value):
        self._setString(2, value)
        return

    def getIsEnabled(self):
        return self._getBool(3)

    def setIsEnabled(self, value):
        self._setBool(3, value)
        return

    def getIsSelected(self):
        return self._getBool(4)

    def setIsSelected(self, value):
        self._setBool(4, value)
        return

    def getIsVisible(self):
        return self._getBool(5)

    def setIsVisible(self, value):
        self._setBool(5, value)
        return

    def _initialize(self):
        super(ButtonCommonModel, self)._initialize()
        self._addViewModelProperty('Counter', CounterModel())
        self._addResourceProperty('label', R.invalid())
        self._addStringProperty('labelString', '')
        self._addBoolProperty('isEnabled', True)
        self._addBoolProperty('isSelected', False)
        self._addBoolProperty('isVisible', True)
        self.onClicked = self._addCommand('onClicked')
        self.onSelected = self._addCommand('onSelected')
        return
