# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/common/selectable_reward_base_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.views.lobby.common.selectable_reward_model import SelectableRewardModel

class SelectableRewardBaseModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(SelectableRewardBaseModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def selectableRewardModel(self):
        return self._getViewModel(0)

    @staticmethod
    def getSelectableRewardModelType():
        return SelectableRewardModel

    def _initialize(self):
        super(SelectableRewardBaseModel, self)._initialize()
        self._addViewModelProperty('selectableRewardModel', SelectableRewardModel())
        return
