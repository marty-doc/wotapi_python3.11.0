# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/tooltips/crew_member_model.py
from frameworks.wulf import Array, ViewModel

class CrewMemberModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(CrewMemberModel, self).__init__(properties=properties, commands=commands)
        return

    def getRole(self):
        return self._getString(0)

    def setRole(self, value):
        self._setString(0, value)
        return

    def getAdditionalRoles(self):
        return self._getArray(1)

    def setAdditionalRoles(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getAdditionalRolesType():
        return unicode

    def _initialize(self):
        super(CrewMemberModel, self)._initialize()
        self._addStringProperty('role', '')
        self._addArrayProperty('additionalRoles', Array())
        return
