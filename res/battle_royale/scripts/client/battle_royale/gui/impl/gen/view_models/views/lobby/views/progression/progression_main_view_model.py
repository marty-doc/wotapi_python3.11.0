# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_main_view_model.py
from enum import IntEnum
from frameworks.wulf import ViewModel
from battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_view_model import ProgressionViewModel

class MainViews(IntEnum):
    PROGRESSION = 0


class ProgressionMainViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(ProgressionMainViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def progressionModel(self):
        return self._getViewModel(0)

    @staticmethod
    def getProgressionModelType():
        return ProgressionViewModel

    def getViewType(self):
        return MainViews(self._getNumber(1))

    def setViewType(self, value):
        self._setNumber(1, value.value)
        return

    def _initialize(self):
        super(ProgressionMainViewModel, self)._initialize()
        self._addViewModelProperty('progressionModel', ProgressionViewModel())
        self._addNumberProperty('viewType')
        return
