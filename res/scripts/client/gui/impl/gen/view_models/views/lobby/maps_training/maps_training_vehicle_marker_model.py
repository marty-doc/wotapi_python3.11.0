# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_vehicle_marker_model.py
from frameworks.wulf import ViewModel

class MapsTrainingVehicleMarkerModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(MapsTrainingVehicleMarkerModel, self).__init__(properties=properties, commands=commands)
        return

    def getTop(self):
        return self._getReal(0)

    def setTop(self, value):
        self._setReal(0, value)
        return

    def _initialize(self):
        super(MapsTrainingVehicleMarkerModel, self)._initialize()
        self._addRealProperty('top', 0.0)
        return
