# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class CommonCongratsViewModel(ViewModel):
    __slots__ = ('onCloseClick', 'onConfirmClick', 'onBackClick')

    def __init__(self, properties=8, commands=3):
        super(CommonCongratsViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getBackground(self):
        return self._getResource(0)

    def setBackground(self, value):
        self._setResource(0, value)
        return

    def getTitle(self):
        return self._getResource(1)

    def setTitle(self, value):
        self._setResource(1, value)
        return

    def getDescription(self):
        return self._getString(2)

    def setDescription(self, value):
        self._setString(2, value)
        return

    def getImage(self):
        return self._getString(3)

    def setImage(self, value):
        self._setString(3, value)
        return

    def getImageAlt(self):
        return self._getString(4)

    def setImageAlt(self, value):
        self._setString(4, value)
        return

    def getConfirmLbl(self):
        return self._getResource(5)

    def setConfirmLbl(self, value):
        self._setResource(5, value)
        return

    def getBackLbl(self):
        return self._getResource(6)

    def setBackLbl(self, value):
        self._setResource(6, value)
        return

    def getNeedReset(self):
        return self._getBool(7)

    def setNeedReset(self, value):
        self._setBool(7, value)
        return

    def _initialize(self):
        super(CommonCongratsViewModel, self)._initialize()
        self._addResourceProperty('background', R.invalid())
        self._addResourceProperty('title', R.invalid())
        self._addStringProperty('description', '')
        self._addStringProperty('image', '')
        self._addStringProperty('imageAlt', '')
        self._addResourceProperty('confirmLbl', R.invalid())
        self._addResourceProperty('backLbl', R.invalid())
        self._addBoolProperty('needReset', False)
        self.onCloseClick = self._addCommand('onCloseClick')
        self.onConfirmClick = self._addCommand('onConfirmClick')
        self.onBackClick = self._addCommand('onBackClick')
        return
