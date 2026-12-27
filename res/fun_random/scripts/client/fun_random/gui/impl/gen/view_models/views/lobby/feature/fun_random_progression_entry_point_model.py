# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/fun_random_progression_entry_point_model.py
from frameworks.wulf import ViewModel
from fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_progression_stage import FunRandomProgressionStage
from fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_progression_state import FunRandomProgressionState

class FunRandomProgressionEntryPointModel(ViewModel):
    __slots__ = ('onShowInfo', )

    def __init__(self, properties=2, commands=1):
        super(FunRandomProgressionEntryPointModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def progressionState(self):
        return self._getViewModel(0)

    @staticmethod
    def getProgressionStateType():
        return FunRandomProgressionState

    @property
    def currentProgressionStage(self):
        return self._getViewModel(1)

    @staticmethod
    def getCurrentProgressionStageType():
        return FunRandomProgressionStage

    def _initialize(self):
        super(FunRandomProgressionEntryPointModel, self)._initialize()
        self._addViewModelProperty('progressionState', FunRandomProgressionState())
        self._addViewModelProperty('currentProgressionStage', FunRandomProgressionStage())
        self.onShowInfo = self._addCommand('onShowInfo')
        return
