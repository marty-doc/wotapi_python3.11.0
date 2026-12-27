# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_platoon_dropdown_model.py
from gui.impl.gen.view_models.views.lobby.platoon.platoon_dropdown_model import PlatoonDropdownModel

class ExtPlatoonDropdownModel(PlatoonDropdownModel):
    __slots__ = ()

    def __init__(self, properties=11, commands=1):
        super(ExtPlatoonDropdownModel, self).__init__(properties=properties, commands=commands)
        return

    def getSelectedDifficulty(self):
        return self._getNumber(10)

    def setSelectedDifficulty(self, value):
        self._setNumber(10, value)
        return

    def _initialize(self):
        super(ExtPlatoonDropdownModel, self)._initialize()
        self._addNumberProperty('selectedDifficulty', 1)
        return
