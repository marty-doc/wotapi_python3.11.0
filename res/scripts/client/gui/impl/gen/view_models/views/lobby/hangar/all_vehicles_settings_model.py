# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/all_vehicles_settings_model.py
from frameworks.wulf import ViewModel

class AllVehiclesSettingsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(AllVehiclesSettingsModel, self).__init__(properties=properties, commands=commands)
        return

    def getCrewEnabled(self):
        return self._getBool(0)

    def setCrewEnabled(self, value):
        self._setBool(0, value)
        return

    def getTtcEnabled(self):
        return self._getBool(1)

    def setTtcEnabled(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(AllVehiclesSettingsModel, self)._initialize()
        self._addBoolProperty('crewEnabled', False)
        self._addBoolProperty('ttcEnabled', False)
        return
