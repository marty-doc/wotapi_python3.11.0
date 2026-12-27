# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/loadout/crew/slot_model.py
from frameworks.wulf import Array, ViewModel

class SlotModel(ViewModel):
    __slots__ = ()
    COMMANDER_ROLE = 'commander'
    RADIOMAN_ROLE = 'radioman'
    DRIVER_ROLE = 'driver'
    GUNNER_ROLE = 'gunner'
    LOADER_ROLE = 'loader'

    def __init__(self, properties=3, commands=0):
        super(SlotModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getNumber(0)

    def setId(self, value):
        self._setNumber(0, value)
        return

    def getTankmanId(self):
        return self._getNumber(1)

    def setTankmanId(self, value):
        self._setNumber(1, value)
        return

    def getRoles(self):
        return self._getArray(2)

    def setRoles(self, value):
        self._setArray(2, value)
        return

    @staticmethod
    def getRolesType():
        return unicode

    def _initialize(self):
        super(SlotModel, self)._initialize()
        self._addNumberProperty('id', 0)
        self._addNumberProperty('tankmanId', -1)
        self._addArrayProperty('roles', Array())
        return
