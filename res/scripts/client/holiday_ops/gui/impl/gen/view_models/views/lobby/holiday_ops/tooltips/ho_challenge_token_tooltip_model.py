# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_challenge_token_tooltip_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class TokenType(Enum):
    MASTERY = 'ho_mastery_challenge_token'
    SIMPLE = 'ho_simple_challenge_token'


class HoChallengeTokenTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(HoChallengeTokenTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getTokenType(self):
        return TokenType(self._getString(0))

    def setTokenType(self, value):
        self._setString(0, value.value)
        return

    def getMissionsAmount(self):
        return self._getNumber(1)

    def setMissionsAmount(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(HoChallengeTokenTooltipModel, self)._initialize()
        self._addStringProperty('tokenType')
        self._addNumberProperty('missionsAmount', 0)
        return
