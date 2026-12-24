# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/pet_name_model.py
from frameworks.wulf import ViewModel

class PetNameModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(PetNameModel, self).__init__(properties=properties, commands=commands)
        return

    def getPetNameID(self):
        return self._getNumber(0)

    def setPetNameID(self, value):
        self._setNumber(0, value)
        return

    def getIsNew(self):
        return self._getBool(1)

    def setIsNew(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(PetNameModel, self)._initialize()
        self._addNumberProperty('petNameID', 0)
        self._addBoolProperty('isNew', False)
        return
