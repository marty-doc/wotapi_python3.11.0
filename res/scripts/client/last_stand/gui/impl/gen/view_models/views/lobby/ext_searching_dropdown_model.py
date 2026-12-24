# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_searching_dropdown_model.py
from gui.impl.gen.view_models.views.lobby.platoon.searching_dropdown_model import SearchingDropdownModel

class ExtSearchingDropdownModel(SearchingDropdownModel):
    __slots__ = ()

    def __init__(self, properties=8, commands=1):
        super(ExtSearchingDropdownModel, self).__init__(properties=properties, commands=commands)
        return

    def getSelectedDifficulty(self):
        return self._getNumber(7)

    def setSelectedDifficulty(self, value):
        self._setNumber(7, value)
        return

    def _initialize(self):
        super(ExtSearchingDropdownModel, self)._initialize()
        self._addNumberProperty('selectedDifficulty', 1)
        return
