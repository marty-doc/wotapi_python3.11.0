# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/main_content/need_repair_content.py
from frameworks.wulf import ViewModel

class NeedRepairContent(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(NeedRepairContent, self).__init__(properties=properties, commands=commands)
        return

    def getRepairPercentage(self):
        return self._getNumber(0)

    def setRepairPercentage(self, value):
        self._setNumber(0, value)
        return

    def getFreeAutoRepair(self):
        return self._getBool(1)

    def setFreeAutoRepair(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(NeedRepairContent, self)._initialize()
        self._addNumberProperty('repairPercentage', 0)
        self._addBoolProperty('freeAutoRepair', False)
        return
