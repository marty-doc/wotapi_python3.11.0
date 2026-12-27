# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/components/resource.py
from frameworks.wulf import ViewModel

class Resource(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(Resource, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getTooltipContentId(self):
        return self._getNumber(1)

    def setTooltipContentId(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(Resource, self)._initialize()
        self._addStringProperty('type', '')
        self._addNumberProperty('tooltipContentId', 0)
        return
