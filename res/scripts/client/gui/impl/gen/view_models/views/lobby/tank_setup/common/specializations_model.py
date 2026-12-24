# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specializations_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.tank_setup.common.specialization_model import SpecializationModel

class SpecializationsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(SpecializationsModel, self).__init__(properties=properties, commands=commands)
        return

    def getSpecializations(self):
        return self._getArray(0)

    def setSpecializations(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getSpecializationsType():
        return SpecializationModel

    def getIsDynamic(self):
        return self._getBool(1)

    def setIsDynamic(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(SpecializationsModel, self)._initialize()
        self._addArrayProperty('specializations', Array())
        self._addBoolProperty('isDynamic', False)
        return
