# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_quest_card_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class CardState(Enum):
    ACTIVE = 'active'
    COMPLETED = 'completed'


class FunRandomQuestCardModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=10, commands=0):
        super(FunRandomQuestCardModel, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return CardState(self._getString(0))

    def setState(self, value):
        self._setString(0, value.value)
        return

    def getCurrentProgress(self):
        return self._getNumber(1)

    def setCurrentProgress(self, value):
        self._setNumber(1, value)
        return

    def getTotalProgress(self):
        return self._getNumber(2)

    def setTotalProgress(self, value):
        self._setNumber(2, value)
        return

    def getDescription(self):
        return self._getString(3)

    def setDescription(self, value):
        self._setString(3, value)
        return

    def getQuestCondition(self):
        return self._getString(4)

    def setQuestCondition(self, value):
        self._setString(4, value)
        return

    def getTotalPoints(self):
        return self._getNumber(5)

    def setTotalPoints(self, value):
        self._setNumber(5, value)
        return

    def getMainBonusCount(self):
        return self._getNumber(6)

    def setMainBonusCount(self, value):
        self._setNumber(6, value)
        return

    def getAltBonusCount(self):
        return self._getNumber(7)

    def setAltBonusCount(self, value):
        self._setNumber(7, value)
        return

    def getTriggerId(self):
        return self._getString(8)

    def setTriggerId(self, value):
        self._setString(8, value)
        return

    def getAnimateCompletion(self):
        return self._getBool(9)

    def setAnimateCompletion(self, value):
        self._setBool(9, value)
        return

    def _initialize(self):
        super(FunRandomQuestCardModel, self)._initialize()
        self._addStringProperty('state')
        self._addNumberProperty('currentProgress', 0)
        self._addNumberProperty('totalProgress', 0)
        self._addStringProperty('description', '')
        self._addStringProperty('questCondition', '')
        self._addNumberProperty('totalPoints', 0)
        self._addNumberProperty('mainBonusCount', 0)
        self._addNumberProperty('altBonusCount', 0)
        self._addStringProperty('triggerId', '')
        self._addBoolProperty('animateCompletion', False)
        return
