# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_tooltip_model.py
from frameworks.wulf import Array, ViewModel

class SeniorityAwardsTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(SeniorityAwardsTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getCategory(self):
        return self._getString(0)

    def setCategory(self, value):
        self._setString(0, value)
        return

    def getMaxCategory(self):
        return self._getString(1)

    def setMaxCategory(self, value):
        self._setString(1, value)
        return

    def getYears(self):
        return self._getNumber(2)

    def setYears(self, value):
        self._setNumber(2, value)
        return

    def getCategories(self):
        return self._getArray(3)

    def setCategories(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getCategoriesType():
        return unicode

    def _initialize(self):
        super(SeniorityAwardsTooltipModel, self)._initialize()
        self._addStringProperty('category', '')
        self._addStringProperty('maxCategory', '')
        self._addNumberProperty('years', 0)
        self._addArrayProperty('categories', Array())
        return
