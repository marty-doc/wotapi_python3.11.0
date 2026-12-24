# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/armor_layer_model.py
from frameworks.wulf import ViewModel

class ArmorLayerModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(ArmorLayerModel, self).__init__(properties=properties, commands=commands)
        return

    def getLayerName(self):
        return self._getString(0)

    def setLayerName(self, value):
        self._setString(0, value)
        return

    def getNominalArmor(self):
        return self._getNumber(1)

    def setNominalArmor(self, value):
        self._setNumber(1, value)
        return

    def getImpactAngle(self):
        return self._getNumber(2)

    def setImpactAngle(self, value):
        self._setNumber(2, value)
        return

    def getResultArmor(self):
        return self._getReal(3)

    def setResultArmor(self, value):
        self._setReal(3, value)
        return

    def getColor(self):
        return self._getString(4)

    def setColor(self, value):
        self._setString(4, value)
        return

    def getCount(self):
        return self._getNumber(5)

    def setCount(self, value):
        self._setNumber(5, value)
        return

    def getReductionFactor(self):
        return self._getNumber(6)

    def setReductionFactor(self, value):
        self._setNumber(6, value)
        return

    def _initialize(self):
        super(ArmorLayerModel, self)._initialize()
        self._addStringProperty('layerName', '')
        self._addNumberProperty('nominalArmor', 0)
        self._addNumberProperty('impactAngle', 0)
        self._addRealProperty('resultArmor', 0.0)
        self._addStringProperty('color', '')
        self._addNumberProperty('count', 0)
        self._addNumberProperty('reductionFactor', 0)
        return
