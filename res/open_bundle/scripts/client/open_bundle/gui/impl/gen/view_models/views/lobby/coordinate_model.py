# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/coordinate_model.py
from frameworks.wulf import ViewModel

class CoordinateModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(CoordinateModel, self).__init__(properties=properties, commands=commands)
        return

    def getX(self):
        return self._getNumber(0)

    def setX(self, value):
        self._setNumber(0, value)
        return

    def getY(self):
        return self._getNumber(1)

    def setY(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(CoordinateModel, self)._initialize()
        self._addNumberProperty('x', 0)
        self._addNumberProperty('y', 0)
        return
