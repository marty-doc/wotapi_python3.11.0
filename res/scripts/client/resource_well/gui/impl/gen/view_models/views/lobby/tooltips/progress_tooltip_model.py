# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/tooltips/progress_tooltip_model.py
from frameworks.wulf import ViewModel

class ProgressTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(ProgressTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getCurrentProgress(self):
        return self._getReal(0)

    def setCurrentProgress(self, value):
        self._setReal(0, value)
        return

    def getProgressDiff(self):
        return self._getReal(1)

    def setProgressDiff(self, value):
        self._setReal(1, value)
        return

    def getNeedShowDiff(self):
        return self._getBool(2)

    def setNeedShowDiff(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(ProgressTooltipModel, self)._initialize()
        self._addRealProperty('currentProgress', 0.0)
        self._addRealProperty('progressDiff', 0.0)
        self._addBoolProperty('needShowDiff', False)
        return
