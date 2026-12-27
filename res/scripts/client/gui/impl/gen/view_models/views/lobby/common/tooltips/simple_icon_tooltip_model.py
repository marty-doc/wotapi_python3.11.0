# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/common/tooltips/simple_icon_tooltip_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class HeaderType(Enum):
    NORMAL = 'normal'
    ATTENTION = 'attention'
    ALERT = 'alert'
    BLOCKER = 'blocker'


class SimpleIconTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(SimpleIconTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getIcon(self):
        return self._getString(0)

    def setIcon(self, value):
        self._setString(0, value)
        return

    def getHeader(self):
        return self._getString(1)

    def setHeader(self, value):
        self._setString(1, value)
        return

    def getBody(self):
        return self._getString(2)

    def setBody(self, value):
        self._setString(2, value)
        return

    def getHeaderType(self):
        return HeaderType(self._getString(3))

    def setHeaderType(self, value):
        self._setString(3, value.value)
        return

    def _initialize(self):
        super(SimpleIconTooltipModel, self)._initialize()
        self._addStringProperty('icon', '')
        self._addStringProperty('header', '')
        self._addStringProperty('body', '')
        self._addStringProperty('headerType')
        return
