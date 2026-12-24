# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/restrictions_model.py
from frameworks.wulf import Array, ViewModel

class RestrictionsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(RestrictionsModel, self).__init__(properties=properties, commands=commands)
        return

    def getAllowedLevels(self):
        return self._getArray(0)

    def setAllowedLevels(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getAllowedLevelsType():
        return int

    def _initialize(self):
        super(RestrictionsModel, self)._initialize()
        self._addArrayProperty('allowedLevels', Array())
        return
