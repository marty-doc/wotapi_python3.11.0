# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/sort_dropdown_item_model.py
from enum import IntEnum
from frameworks.wulf import ViewModel

class SortingTypeEnum(IntEnum):
    DEFAULT = 0
    COMMON = 1
    LEGENDARY = 2


class SortDropdownItemModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(SortDropdownItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsSelected(self):
        return self._getBool(0)

    def setIsSelected(self, value):
        self._setBool(0, value)
        return

    def getIsEnabled(self):
        return self._getBool(1)

    def setIsEnabled(self, value):
        self._setBool(1, value)
        return

    def getMType(self):
        return SortingTypeEnum(self._getNumber(2))

    def setMType(self, value):
        self._setNumber(2, value.value)
        return

    def _initialize(self):
        super(SortDropdownItemModel, self)._initialize()
        self._addBoolProperty('isSelected', False)
        self._addBoolProperty('isEnabled', False)
        self._addNumberProperty('mType', SortingTypeEnum.DEFAULT.value)
        return
