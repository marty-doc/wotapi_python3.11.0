# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicles_info_model.py
from frameworks.wulf import Map, ViewModel

class VehiclesInfoModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(VehiclesInfoModel, self).__init__(properties=properties, commands=commands)
        return

    def getVehicles(self):
        return self._getMap(0)

    def setVehicles(self, value):
        self._setMap(0, value)
        return

    @staticmethod
    def getVehiclesType():
        return (unicode, unicode)

    def _initialize(self):
        super(VehiclesInfoModel, self)._initialize()
        self._addMapProperty('vehicles', Map(unicode, unicode))
        return
