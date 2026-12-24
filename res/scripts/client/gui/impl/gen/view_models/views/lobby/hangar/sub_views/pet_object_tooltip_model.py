# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/pet_object_tooltip_model.py
from frameworks.wulf import ViewModel

class PetObjectTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(PetObjectTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsStorageTooltipVisible(self):
        return self._getBool(0)

    def setIsStorageTooltipVisible(self, value):
        self._setBool(0, value)
        return

    def getIs3dObjectTooltipVisible(self):
        return self._getBool(1)

    def setIs3dObjectTooltipVisible(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(PetObjectTooltipModel, self)._initialize()
        self._addBoolProperty('isStorageTooltipVisible', False)
        self._addBoolProperty('is3dObjectTooltipVisible', False)
        return
