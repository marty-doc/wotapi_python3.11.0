# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_box_answers_model.py
from frameworks.wulf import Array, ViewModel

class MapBoxAnswersModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(MapBoxAnswersModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsMultipleChoice(self):
        return self._getBool(0)

    def setIsMultipleChoice(self, value):
        self._setBool(0, value)
        return

    def getVariants(self):
        return self._getArray(1)

    def setVariants(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getVariantsType():
        return unicode

    def getSelectedVariants(self):
        return self._getArray(2)

    def setSelectedVariants(self, value):
        self._setArray(2, value)
        return

    @staticmethod
    def getSelectedVariantsType():
        return unicode

    def _initialize(self):
        super(MapBoxAnswersModel, self)._initialize()
        self._addBoolProperty('isMultipleChoice', False)
        self._addArrayProperty('variants', Array())
        self._addArrayProperty('selectedVariants', Array())
        return
