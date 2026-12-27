# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/retrain_role_model.py
from frameworks.wulf import ViewModel

class RetrainRoleModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(RetrainRoleModel, self).__init__(properties=properties, commands=commands)
        return

    def getIconName(self):
        return self._getString(0)

    def setIconName(self, value):
        self._setString(0, value)
        return

    def getIsTaken(self):
        return self._getBool(1)

    def setIsTaken(self, value):
        self._setBool(1, value)
        return

    def getRolesCount(self):
        return self._getNumber(2)

    def setRolesCount(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(RetrainRoleModel, self)._initialize()
        self._addStringProperty('iconName', '')
        self._addBoolProperty('isTaken', False)
        self._addNumberProperty('rolesCount', 0)
        return
