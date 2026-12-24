# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_equipment_statistics_model.py
from frameworks.wulf import ViewModel

class HoEquipmentStatisticsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(HoEquipmentStatisticsModel, self).__init__(properties=properties, commands=commands)
        return

    def getEquipmentName(self):
        return self._getString(0)

    def setEquipmentName(self, value):
        self._setString(0, value)
        return

    def getTier(self):
        return self._getNumber(1)

    def setTier(self, value):
        self._setNumber(1, value)
        return

    def getCount(self):
        return self._getNumber(2)

    def setCount(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(HoEquipmentStatisticsModel, self)._initialize()
        self._addStringProperty('equipmentName', '')
        self._addNumberProperty('tier', 1)
        self._addNumberProperty('count', 0)
        return
