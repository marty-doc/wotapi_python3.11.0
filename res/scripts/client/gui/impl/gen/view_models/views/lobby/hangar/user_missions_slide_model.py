# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/user_missions_slide_model.py
from frameworks.wulf import ViewModel

class UserMissionsSlideModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(UserMissionsSlideModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getString(0)

    def setId(self, value):
        self._setString(0, value)
        return

    def getWeight(self):
        return self._getNumber(1)

    def setWeight(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(UserMissionsSlideModel, self)._initialize()
        self._addStringProperty('id', '')
        self._addNumberProperty('weight', 0)
        return
