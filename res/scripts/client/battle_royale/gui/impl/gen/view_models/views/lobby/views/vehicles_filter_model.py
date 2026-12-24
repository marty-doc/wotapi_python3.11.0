# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/vehicles_filter_model.py
from frameworks.wulf import Array, ViewModel

class VehiclesFilterModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(VehiclesFilterModel, self).__init__(properties=properties, commands=commands)
        return

    def getCarouselRowCount(self):
        return self._getNumber(0)

    def setCarouselRowCount(self, value):
        self._setNumber(0, value)
        return

    def getNationsOrder(self):
        return self._getArray(1)

    def setNationsOrder(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getNationsOrderType():
        return unicode

    def _initialize(self):
        super(VehiclesFilterModel, self)._initialize()
        self._addNumberProperty('carouselRowCount', -1)
        self._addArrayProperty('nationsOrder', Array())
        return
