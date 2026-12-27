# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/base_crew_view_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class BaseCrewViewModel(ViewModel):
    __slots__ = ('onAbout', 'onClose', 'onBack', 'onHangar')

    def __init__(self, properties=2, commands=4):
        super(BaseCrewViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getBackButtonLabel(self):
        return self._getResource(0)

    def setBackButtonLabel(self, value):
        self._setResource(0, value)
        return

    def getIsButtonBarVisible(self):
        return self._getBool(1)

    def setIsButtonBarVisible(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(BaseCrewViewModel, self)._initialize()
        self._addResourceProperty('backButtonLabel', R.invalid())
        self._addBoolProperty('isButtonBarVisible', True)
        self.onAbout = self._addCommand('onAbout')
        self.onClose = self._addCommand('onClose')
        self.onBack = self._addCommand('onBack')
        self.onHangar = self._addCommand('onHangar')
        return
