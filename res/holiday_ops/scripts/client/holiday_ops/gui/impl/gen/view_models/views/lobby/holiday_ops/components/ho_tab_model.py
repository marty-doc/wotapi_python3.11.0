# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_tab_model.py
from frameworks.wulf import ViewModel

class HoTabModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(HoTabModel, self).__init__(properties=properties, commands=commands)
        return

    def getName(self):
        return self._getString(0)

    def setName(self, value):
        self._setString(0, value)
        return

    def getUnseenCount(self):
        return self._getNumber(1)

    def setUnseenCount(self, value):
        self._setNumber(1, value)
        return

    def getInfoCount(self):
        return self._getNumber(2)

    def setInfoCount(self, value):
        self._setNumber(2, value)
        return

    def getIconName(self):
        return self._getString(3)

    def setIconName(self, value):
        self._setString(3, value)
        return

    def getIsCompleted(self):
        return self._getBool(4)

    def setIsCompleted(self, value):
        self._setBool(4, value)
        return

    def _initialize(self):
        super(HoTabModel, self)._initialize()
        self._addStringProperty('name', '')
        self._addNumberProperty('unseenCount', 0)
        self._addNumberProperty('infoCount', 0)
        self._addStringProperty('iconName', '')
        self._addBoolProperty('isCompleted', False)
        return
