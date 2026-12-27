# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/user_model.py
from frameworks.wulf import ViewModel

class UserModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(UserModel, self).__init__(properties=properties, commands=commands)
        return

    def getName(self):
        return self._getString(0)

    def setName(self, value):
        self._setString(0, value)
        return

    def getIsCurrentUser(self):
        return self._getBool(1)

    def setIsCurrentUser(self, value):
        self._setBool(1, value)
        return

    def getIsReady(self):
        return self._getBool(2)

    def setIsReady(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(UserModel, self)._initialize()
        self._addStringProperty('name', '')
        self._addBoolProperty('isCurrentUser', False)
        self._addBoolProperty('isReady', False)
        return
