# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class ImageSubstitutionViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(ImageSubstitutionViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getPath(self):
        return self._getResource(0)

    def setPath(self, value):
        self._setResource(0, value)
        return

    def getPlaceholder(self):
        return self._getString(1)

    def setPlaceholder(self, value):
        self._setString(1, value)
        return

    def getMarginTop(self):
        return self._getNumber(2)

    def setMarginTop(self, value):
        self._setNumber(2, value)
        return

    def getMarginRight(self):
        return self._getNumber(3)

    def setMarginRight(self, value):
        self._setNumber(3, value)
        return

    def getMarginBottom(self):
        return self._getNumber(4)

    def setMarginBottom(self, value):
        self._setNumber(4, value)
        return

    def getMarginLeft(self):
        return self._getNumber(5)

    def setMarginLeft(self, value):
        self._setNumber(5, value)
        return

    def _initialize(self):
        super(ImageSubstitutionViewModel, self)._initialize()
        self._addResourceProperty('path', R.invalid())
        self._addStringProperty('placeholder', '')
        self._addNumberProperty('marginTop', 0)
        self._addNumberProperty('marginRight', 0)
        self._addNumberProperty('marginBottom', 0)
        self._addNumberProperty('marginLeft', 0)
        return
