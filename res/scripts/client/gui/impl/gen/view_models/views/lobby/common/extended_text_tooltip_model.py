# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/common/extended_text_tooltip_model.py
from frameworks.wulf import ViewModel

class ExtendedTextTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(ExtendedTextTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getText(self):
        return self._getString(0)

    def setText(self, value):
        self._setString(0, value)
        return

    def getStringifyKwargs(self):
        return self._getString(1)

    def setStringifyKwargs(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(ExtendedTextTooltipModel, self)._initialize()
        self._addStringProperty('text', '')
        self._addStringProperty('stringifyKwargs', '')
        return
