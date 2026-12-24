# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/nation_change/nation_change_instruction_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class NationChangeInstructionModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(NationChangeInstructionModel, self).__init__(properties=properties, commands=commands)
        return

    def getImage(self):
        return self._getResource(0)

    def setImage(self, value):
        self._setResource(0, value)
        return

    def getIsInstalled(self):
        return self._getBool(1)

    def setIsInstalled(self, value):
        self._setBool(1, value)
        return

    def getIsActive(self):
        return self._getBool(2)

    def setIsActive(self, value):
        self._setBool(2, value)
        return

    def getIsPerkReplace(self):
        return self._getBool(3)

    def setIsPerkReplace(self, value):
        self._setBool(3, value)
        return

    def getIntCD(self):
        return self._getNumber(4)

    def setIntCD(self, value):
        self._setNumber(4, value)
        return

    def getLayoutIDx(self):
        return self._getNumber(5)

    def setLayoutIDx(self, value):
        self._setNumber(5, value)
        return

    def _initialize(self):
        super(NationChangeInstructionModel, self)._initialize()
        self._addResourceProperty('image', R.invalid())
        self._addBoolProperty('isInstalled', False)
        self._addBoolProperty('isActive', False)
        self._addBoolProperty('isPerkReplace', False)
        self._addNumberProperty('intCD', 0)
        self._addNumberProperty('layoutIDx', 0)
        return
