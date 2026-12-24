# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/ho_max_level_rewards_model.py
from frameworks.wulf import ViewModel

class HoMaxLevelRewardsModel(ViewModel):
    __slots__ = ('onAccept', )

    def __init__(self, properties=4, commands=1):
        super(HoMaxLevelRewardsModel, self).__init__(properties=properties, commands=commands)
        return

    def getObjectType(self):
        return self._getString(0)

    def setObjectType(self, value):
        self._setString(0, value)
        return

    def getLevel(self):
        return self._getNumber(1)

    def setLevel(self, value):
        self._setNumber(1, value)
        return

    def getToysCount(self):
        return self._getNumber(2)

    def setToysCount(self, value):
        self._setNumber(2, value)
        return

    def getIsVisible(self):
        return self._getBool(3)

    def setIsVisible(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(HoMaxLevelRewardsModel, self)._initialize()
        self._addStringProperty('objectType', '')
        self._addNumberProperty('level', 0)
        self._addNumberProperty('toysCount', 0)
        self._addBoolProperty('isVisible', False)
        self.onAccept = self._addCommand('onAccept')
        return
