# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/reward/ho_pet_reward_view_model.py
from frameworks.wulf import Array, ViewModel

class HoPetRewardViewModel(ViewModel):
    __slots__ = ('onGoToPetDen', 'onVideoStarted', 'onVideoStopped')

    def __init__(self, properties=6, commands=3):
        super(HoPetRewardViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getPetNameID(self):
        return self._getNumber(0)

    def setPetNameID(self, value):
        self._setNumber(0, value)
        return

    def getBreedName(self):
        return self._getString(1)

    def setBreedName(self, value):
        self._setString(1, value)
        return

    def getIsViewAccessible(self):
        return self._getBool(2)

    def setIsViewAccessible(self, value):
        self._setBool(2, value)
        return

    def getIsPetDenAvailable(self):
        return self._getBool(3)

    def setIsPetDenAvailable(self, value):
        self._setBool(3, value)
        return

    def getIsDayHangar(self):
        return self._getBool(4)

    def setIsDayHangar(self, value):
        self._setBool(4, value)
        return

    def getPromotionBonuses(self):
        return self._getArray(5)

    def setPromotionBonuses(self, value):
        self._setArray(5, value)
        return

    @staticmethod
    def getPromotionBonusesType():
        return unicode

    def _initialize(self):
        super(HoPetRewardViewModel, self)._initialize()
        self._addNumberProperty('petNameID', 0)
        self._addStringProperty('breedName', '')
        self._addBoolProperty('isViewAccessible', True)
        self._addBoolProperty('isPetDenAvailable', True)
        self._addBoolProperty('isDayHangar', False)
        self._addArrayProperty('promotionBonuses', Array())
        self.onGoToPetDen = self._addCommand('onGoToPetDen')
        self.onVideoStarted = self._addCommand('onVideoStarted')
        self.onVideoStopped = self._addCommand('onVideoStopped')
        return
