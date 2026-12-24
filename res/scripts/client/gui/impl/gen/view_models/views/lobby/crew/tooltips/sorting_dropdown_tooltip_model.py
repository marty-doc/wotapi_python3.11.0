# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/sorting_dropdown_tooltip_model.py
from frameworks.wulf import ViewModel

class SortingDropdownTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(SortingDropdownTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getShowSortingSelectionWarning(self):
        return self._getBool(0)

    def setShowSortingSelectionWarning(self, value):
        self._setBool(0, value)
        return

    def getIsSortingDisabled(self):
        return self._getBool(1)

    def setIsSortingDisabled(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(SortingDropdownTooltipModel, self)._initialize()
        self._addBoolProperty('showSortingSelectionWarning', False)
        self._addBoolProperty('isSortingDisabled', False)
        return
