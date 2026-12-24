# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/medal_tooltip_view_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class MedalTooltipViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(MedalTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getName(self):
        return self._getResource(0)

    def setName(self, value):
        self._setResource(0, value)
        return

    def getImage(self):
        return self._getResource(1)

    def setImage(self, value):
        self._setResource(1, value)
        return

    def getConditions(self):
        return self._getResource(2)

    def setConditions(self, value):
        self._setResource(2, value)
        return

    def getDescription(self):
        return self._getResource(3)

    def setDescription(self, value):
        self._setResource(3, value)
        return

    def _initialize(self):
        super(MedalTooltipViewModel, self)._initialize()
        self._addResourceProperty('name', R.invalid())
        self._addResourceProperty('image', R.invalid())
        self._addResourceProperty('conditions', R.invalid())
        self._addResourceProperty('description', R.invalid())
        return
