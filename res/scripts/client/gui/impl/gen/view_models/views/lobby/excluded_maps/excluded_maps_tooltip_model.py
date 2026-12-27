# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/excluded_maps/excluded_maps_tooltip_model.py
from frameworks.wulf import ViewModel

class ExcludedMapsTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(ExcludedMapsTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getMapCount(self):
        return self._getNumber(0)

    def setMapCount(self, value):
        self._setNumber(0, value)
        return

    def getMaxCooldownTimeStr(self):
        return self._getString(1)

    def setMaxCooldownTimeStr(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(ExcludedMapsTooltipModel, self)._initialize()
        self._addNumberProperty('mapCount', 0)
        self._addStringProperty('maxCooldownTimeStr', '')
        return
