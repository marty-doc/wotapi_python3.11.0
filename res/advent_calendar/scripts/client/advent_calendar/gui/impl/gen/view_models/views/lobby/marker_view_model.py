# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/marker_view_model.py
from frameworks.wulf import ViewModel

class MarkerViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(MarkerViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getAvailableDoorsAmount(self):
        return self._getNumber(0)

    def setAvailableDoorsAmount(self, value):
        self._setNumber(0, value)
        return

    def getIsVisible(self):
        return self._getBool(1)

    def setIsVisible(self, value):
        self._setBool(1, value)
        return

    def getIsPostEvent(self):
        return self._getBool(2)

    def setIsPostEvent(self, value):
        self._setBool(2, value)
        return

    def getIsAnimationEnabled(self):
        return self._getBool(3)

    def setIsAnimationEnabled(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(MarkerViewModel, self)._initialize()
        self._addNumberProperty('availableDoorsAmount', 0)
        self._addBoolProperty('isVisible', True)
        self._addBoolProperty('isPostEvent', False)
        self._addBoolProperty('isAnimationEnabled', False)
        return
