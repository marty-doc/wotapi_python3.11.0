# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/format_string_arg_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class FormatStringArgModel(ViewModel):
    __slots__ = ()
    ALIGN_LEFT = 'left'
    ALIGN_RIGHT = 'right'
    ALIGN_CENTER = 'center'

    def __init__(self, properties=5, commands=0):
        super(FormatStringArgModel, self).__init__(properties=properties, commands=commands)
        return

    def getValue(self):
        return self._getString(0)

    def setValue(self, value):
        self._setString(0, value)
        return

    def getName(self):
        return self._getString(1)

    def setName(self, value):
        self._setString(1, value)
        return

    def getStyle(self):
        return self._getResource(2)

    def setStyle(self, value):
        self._setResource(2, value)
        return

    def getAlign(self):
        return self._getString(3)

    def setAlign(self, value):
        self._setString(3, value)
        return

    def getHardSpace(self):
        return self._getBool(4)

    def setHardSpace(self, value):
        self._setBool(4, value)
        return

    def _initialize(self):
        super(FormatStringArgModel, self)._initialize()
        self._addStringProperty('value', '')
        self._addStringProperty('name', '')
        self._addResourceProperty('style', R.invalid())
        self._addStringProperty('align', 'left')
        self._addBoolProperty('hardSpace', False)
        return
