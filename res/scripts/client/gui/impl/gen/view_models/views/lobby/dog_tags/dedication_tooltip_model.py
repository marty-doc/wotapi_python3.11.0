# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dedication_tooltip_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen import R

class DedicationTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(DedicationTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getCurrentGrade(self):
        return self._getNumber(0)

    def setCurrentGrade(self, value):
        self._setNumber(0, value)
        return

    def getGradeValues(self):
        return self._getArray(1)

    def setGradeValues(self, value):
        self._setArray(1, value)
        return

    def getComponentTitle(self):
        return self._getResource(2)

    def setComponentTitle(self, value):
        self._setResource(2, value)
        return

    def getProgressNumberType(self):
        return self._getString(3)

    def setProgressNumberType(self, value):
        self._setString(3, value)
        return

    def _initialize(self):
        super(DedicationTooltipModel, self)._initialize()
        self._addNumberProperty('currentGrade', 0)
        self._addArrayProperty('gradeValues', Array())
        self._addResourceProperty('componentTitle', R.invalid())
        self._addStringProperty('progressNumberType', '')
        return
