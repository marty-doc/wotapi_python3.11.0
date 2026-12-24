# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tankman_restore_info.py
from frameworks.wulf import ViewModel

class TankmanRestoreInfo(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(TankmanRestoreInfo, self).__init__(properties=properties, commands=commands)
        return

    def getFreePeriod(self):
        return self._getNumber(0)

    def setFreePeriod(self, value):
        self._setNumber(0, value)
        return

    def getPaidPeriod(self):
        return self._getNumber(1)

    def setPaidPeriod(self, value):
        self._setNumber(1, value)
        return

    def getRecoverPrice(self):
        return self._getNumber(2)

    def setRecoverPrice(self, value):
        self._setNumber(2, value)
        return

    def getMembersBuffer(self):
        return self._getNumber(3)

    def setMembersBuffer(self, value):
        self._setNumber(3, value)
        return

    def _initialize(self):
        super(TankmanRestoreInfo, self)._initialize()
        self._addNumberProperty('freePeriod', 0)
        self._addNumberProperty('paidPeriod', 0)
        self._addNumberProperty('recoverPrice', 0)
        self._addNumberProperty('membersBuffer', 0)
        return
