# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/kpi_equip_level_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.tank_setup.kpi_equip_level_data_model import KpiEquipLevelDataModel

class KpiEquipLevelModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(KpiEquipLevelModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getString(0)

    def setId(self, value):
        self._setString(0, value)
        return

    def getValue(self):
        return self._getArray(1)

    def setValue(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getValueType():
        return KpiEquipLevelDataModel

    def _initialize(self):
        super(KpiEquipLevelModel, self)._initialize()
        self._addStringProperty('id', '')
        self._addArrayProperty('value', Array())
        return
