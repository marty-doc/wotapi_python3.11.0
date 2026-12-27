# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/vignette_model.py
from frameworks.wulf import ViewModel

class VignetteModel(ViewModel):
    __slots__ = ()
    PATH = 'coui://holiday_ops/gui/gameface/_dist/production/mono/plugins/holiday_ops/vignette/vignette.js'

    def __init__(self, properties=1, commands=0):
        super(VignetteModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsHolidayOpsHangarActive(self):
        return self._getBool(0)

    def setIsHolidayOpsHangarActive(self, value):
        self._setBool(0, value)
        return

    def _initialize(self):
        super(VignetteModel, self)._initialize()
        self._addBoolProperty('isHolidayOpsHangarActive', False)
        return
