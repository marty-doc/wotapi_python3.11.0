# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/base_capture_info_model.py
from frameworks.wulf import ViewModel

class BaseCaptureInfoModel(ViewModel):
    __slots__ = ()
    CAPTURE_POINTS = 'capturePoints'
    DROPPED_CAPTURE_POINTS = 'droppedCapturePoints'

    def __init__(self, properties=2, commands=0):
        super(BaseCaptureInfoModel, self).__init__(properties=properties, commands=commands)
        return

    def getCapturePoints(self):
        return self._getNumber(0)

    def setCapturePoints(self, value):
        self._setNumber(0, value)
        return

    def getDroppedCapturePoints(self):
        return self._getNumber(1)

    def setDroppedCapturePoints(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(BaseCaptureInfoModel, self)._initialize()
        self._addNumberProperty('capturePoints', 0)
        self._addNumberProperty('droppedCapturePoints', 0)
        return
