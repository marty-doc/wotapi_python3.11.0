# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_with_roman_numbers_model.py
from frameworks.wulf import ViewModel

class HoWithRomanNumbersModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(HoWithRomanNumbersModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsRomanNumbersAllowed(self):
        return self._getBool(0)

    def setIsRomanNumbersAllowed(self, value):
        self._setBool(0, value)
        return

    def _initialize(self):
        super(HoWithRomanNumbersModel, self)._initialize()
        self._addBoolProperty('isRomanNumbersAllowed', True)
        return
