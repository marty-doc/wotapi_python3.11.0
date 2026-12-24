# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/feature_tooltip_view_model.py
from frameworks.wulf import ViewModel

class FeatureTooltipViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(FeatureTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsUnlocked(self):
        return self._getBool(0)

    def setIsUnlocked(self, value):
        self._setBool(0, value)
        return

    def getLevel(self):
        return self._getNumber(1)

    def setLevel(self, value):
        self._setNumber(1, value)
        return

    def getIsDisabled(self):
        return self._getBool(2)

    def setIsDisabled(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(FeatureTooltipViewModel, self)._initialize()
        self._addBoolProperty('isUnlocked', False)
        self._addNumberProperty('level', 0)
        self._addBoolProperty('isDisabled', False)
        return
