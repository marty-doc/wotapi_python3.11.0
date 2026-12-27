# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/range_model.py
from frameworks.wulf import ViewModel

class RangeModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(RangeModel, self).__init__(properties=properties, commands=commands)
        return

    def getFrom(self):
        return self._getNumber(0)

    def setFrom(self, value):
        self._setNumber(0, value)
        return

    def getTo(self):
        return self._getNumber(1)

    def setTo(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(RangeModel, self)._initialize()
        self._addNumberProperty('from', 0)
        self._addNumberProperty('to', 0)
        return
