# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/surprise_gift_view_model.py
from frameworks.wulf import ViewModel

class SurpriseGiftViewModel(ViewModel):
    __slots__ = ('onGoToHangar', )

    def __init__(self, properties=2, commands=1):
        super(SurpriseGiftViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getDescription(self):
        return self._getString(0)

    def setDescription(self, value):
        self._setString(0, value)
        return

    def getVehicleName(self):
        return self._getString(1)

    def setVehicleName(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(SurpriseGiftViewModel, self)._initialize()
        self._addStringProperty('description', '')
        self._addStringProperty('vehicleName', '')
        self.onGoToHangar = self._addCommand('onGoToHangar')
        return
