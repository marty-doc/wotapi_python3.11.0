# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/qualification_model.py
from frameworks.wulf import ViewModel

class QualificationModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(QualificationModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsActive(self):
        return self._getBool(0)

    def setIsActive(self, value):
        self._setBool(0, value)
        return

    def getBattlesCount(self):
        return self._getNumber(1)

    def setBattlesCount(self, value):
        self._setNumber(1, value)
        return

    def getMaxBattlesCount(self):
        return self._getNumber(2)

    def setMaxBattlesCount(self, value):
        self._setNumber(2, value)
        return

    def getIsRatingCalculation(self):
        return self._getBool(3)

    def setIsRatingCalculation(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(QualificationModel, self)._initialize()
        self._addBoolProperty('isActive', False)
        self._addNumberProperty('battlesCount', 0)
        self._addNumberProperty('maxBattlesCount', 0)
        self._addBoolProperty('isRatingCalculation', False)
        return
