# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/commendationStateModel.py
from enum import Enum
from frameworks.wulf import ViewModel

class CommendationStateEnum(Enum):
    UNAVAILABLE = 'unavailable'
    COMMENDFIRST = 'commendFirst'
    COMMENDBACK = 'commendBack'
    OUTGOINGCOMMENDATION = 'outgoingCommendation'
    MUTUALCOMMENDATION = 'mutualCommendation'


class CommendationStateModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(CommendationStateModel, self).__init__(properties=properties, commands=commands)
        return

    def getCommendationState(self):
        return CommendationStateEnum(self._getString(0))

    def setCommendationState(self, value):
        self._setString(0, value.value)
        return

    def getIsNewState(self):
        return self._getBool(1)

    def setIsNewState(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(CommendationStateModel, self)._initialize()
        self._addStringProperty('commendationState', CommendationStateEnum.UNAVAILABLE.value)
        self._addBoolProperty('isNewState', False)
        return
