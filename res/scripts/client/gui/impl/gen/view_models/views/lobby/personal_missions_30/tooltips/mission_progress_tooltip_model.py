# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/tooltips/mission_progress_tooltip_model.py
from frameworks.wulf import Array, ViewModel

class MissionProgressTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(MissionProgressTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getTotalMissionsAmount(self):
        return self._getNumber(0)

    def setTotalMissionsAmount(self, value):
        self._setNumber(0, value)
        return

    def getCompletedMissionsAmount(self):
        return self._getNumber(1)

    def setCompletedMissionsAmount(self, value):
        self._setNumber(1, value)
        return

    def getVehicles(self):
        return self._getArray(2)

    def setVehicles(self, value):
        self._setArray(2, value)
        return

    @staticmethod
    def getVehiclesType():
        return unicode

    def _initialize(self):
        super(MissionProgressTooltipModel, self)._initialize()
        self._addNumberProperty('totalMissionsAmount', 0)
        self._addNumberProperty('completedMissionsAmount', 0)
        self._addArrayProperty('vehicles', Array())
        return
