# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/new_operation_banner.py
from enum import Enum
from frameworks.wulf import ViewModel

class BannerState(Enum):
    DEFAULT = 'default'
    COMPLETED_WITH_HONOR = 'completedWithHonor'
    COMPLETED = 'completed'


class NewOperationBanner(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(NewOperationBanner, self).__init__(properties=properties, commands=commands)
        return

    def getOperationId(self):
        return self._getNumber(0)

    def setOperationId(self, value):
        self._setNumber(0, value)
        return

    def getBannerState(self):
        return BannerState(self._getString(1))

    def setBannerState(self, value):
        self._setString(1, value.value)
        return

    def getFirstTimeEntrance(self):
        return self._getBool(2)

    def setFirstTimeEntrance(self, value):
        self._setBool(2, value)
        return

    def getEnabled(self):
        return self._getBool(3)

    def setEnabled(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(NewOperationBanner, self)._initialize()
        self._addNumberProperty('operationId', 0)
        self._addStringProperty('bannerState', BannerState.DEFAULT.value)
        self._addBoolProperty('firstTimeEntrance', True)
        self._addBoolProperty('enabled', True)
        return
