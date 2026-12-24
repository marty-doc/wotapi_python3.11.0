# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_box_intro_model.py
from frameworks.wulf import ViewModel

class MapBoxIntroModel(ViewModel):
    __slots__ = ('onClose', )

    def __init__(self, properties=2, commands=1):
        super(MapBoxIntroModel, self).__init__(properties=properties, commands=commands)
        return

    def getDate(self):
        return self._getNumber(0)

    def setDate(self, value):
        self._setNumber(0, value)
        return

    def getIsActive(self):
        return self._getBool(1)

    def setIsActive(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(MapBoxIntroModel, self)._initialize()
        self._addNumberProperty('date', 0)
        self._addBoolProperty('isActive', False)
        self.onClose = self._addCommand('onClose')
        return
