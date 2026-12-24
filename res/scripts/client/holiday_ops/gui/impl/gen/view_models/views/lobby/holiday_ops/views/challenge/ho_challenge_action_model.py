# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/ho_challenge_action_model.py
from frameworks.wulf import ViewModel

class HoChallengeActionModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(HoChallengeActionModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsSeparator(self):
        return self._getBool(0)

    def setIsSeparator(self, value):
        self._setBool(0, value)
        return

    def getType(self):
        return self._getString(1)

    def setType(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(HoChallengeActionModel, self)._initialize()
        self._addBoolProperty('isSeparator', False)
        self._addStringProperty('type', 'action_empty')
        return
