# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/simple_tooltip_model.py
from frameworks.wulf import ViewModel

class SimpleTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(SimpleTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getPayload(self):
        return self._getString(0)

    def setPayload(self, value):
        self._setString(0, value)
        return

    def _initialize(self):
        super(SimpleTooltipModel, self)._initialize()
        self._addStringProperty('payload', '')
        return
