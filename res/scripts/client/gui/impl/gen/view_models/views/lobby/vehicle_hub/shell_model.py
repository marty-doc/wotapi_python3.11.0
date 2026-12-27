# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/shell_model.py
from frameworks.wulf import ViewModel

class ShellModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(ShellModel, self).__init__(properties=properties, commands=commands)
        return

    def getIntCD(self):
        return self._getNumber(0)

    def setIntCD(self, value):
        self._setNumber(0, value)
        return

    def getItemType(self):
        return self._getString(1)

    def setItemType(self, value):
        self._setString(1, value)
        return

    def getIsPremium(self):
        return self._getBool(2)

    def setIsPremium(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(ShellModel, self)._initialize()
        self._addNumberProperty('intCD', 0)
        self._addStringProperty('itemType', '')
        self._addBoolProperty('isPremium', False)
        return
