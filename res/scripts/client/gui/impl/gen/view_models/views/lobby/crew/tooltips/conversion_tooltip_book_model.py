# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/conversion_tooltip_book_model.py
from frameworks.wulf import ViewModel

class ConversionTooltipBookModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(ConversionTooltipBookModel, self).__init__(properties=properties, commands=commands)
        return

    def getIcon(self):
        return self._getString(0)

    def setIcon(self, value):
        self._setString(0, value)
        return

    def getTitle(self):
        return self._getString(1)

    def setTitle(self, value):
        self._setString(1, value)
        return

    def getNation(self):
        return self._getString(2)

    def setNation(self, value):
        self._setString(2, value)
        return

    def getValue(self):
        return self._getNumber(3)

    def setValue(self, value):
        self._setNumber(3, value)
        return

    def _initialize(self):
        super(ConversionTooltipBookModel, self)._initialize()
        self._addStringProperty('icon', '')
        self._addStringProperty('title', '')
        self._addStringProperty('nation', '')
        self._addNumberProperty('value', 0)
        return
