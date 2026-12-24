# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py
from enum import IntEnum
from frameworks.wulf import Array
from gui.impl.gen import R
from gui.impl.gen.view_models.views.lobby.common.mode_performance_model import ModePerformanceModel
from gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_base_widget_model import ModeSelectorBaseWidgetModel
from gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_card_model import ModeSelectorCardModel
from gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_reward_model import ModeSelectorRewardModel

class BattlePassState(IntEnum):
    NONE = 0
    STATIC = 1
    NEW = 2


class ModeSelectorNormalCardModel(ModeSelectorCardModel):
    __slots__ = ()

    def __init__(self, properties=22, commands=0):
        super(ModeSelectorNormalCardModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def widget(self):
        return self._getViewModel(10)

    @staticmethod
    def getWidgetType():
        return ModeSelectorBaseWidgetModel

    @property
    def performance(self):
        return self._getViewModel(11)

    @staticmethod
    def getPerformanceType():
        return ModePerformanceModel

    def getName(self):
        return self._getString(12)

    def setName(self, value):
        self._setString(12, value)
        return

    def getEventName(self):
        return self._getString(13)

    def setEventName(self, value):
        self._setString(13, value)
        return

    def getStatusNotActive(self):
        return self._getString(14)

    def setStatusNotActive(self, value):
        self._setString(14, value)
        return

    def getStatusActive(self):
        return self._getString(15)

    def setStatusActive(self, value):
        self._setString(15, value)
        return

    def getDescription(self):
        return self._getString(16)

    def setDescription(self, value):
        self._setString(16, value)
        return

    def getConditions(self):
        return self._getString(17)

    def setConditions(self, value):
        self._setString(17, value)
        return

    def getTimeLeft(self):
        return self._getString(18)

    def setTimeLeft(self, value):
        self._setString(18, value)
        return

    def getRewardList(self):
        return self._getArray(19)

    def setRewardList(self, value):
        self._setArray(19, value)
        return

    @staticmethod
    def getRewardListType():
        return ModeSelectorRewardModel

    def getBattlePassState(self):
        return BattlePassState(self._getNumber(20))

    def setBattlePassState(self, value):
        self._setNumber(20, value.value)
        return

    def getExternalPath(self):
        return self._getResource(21)

    def setExternalPath(self, value):
        self._setResource(21, value)
        return

    def _initialize(self):
        super(ModeSelectorNormalCardModel, self)._initialize()
        self._addViewModelProperty('widget', ModeSelectorBaseWidgetModel())
        self._addViewModelProperty('performance', ModePerformanceModel())
        self._addStringProperty('name', '')
        self._addStringProperty('eventName', '')
        self._addStringProperty('statusNotActive', '')
        self._addStringProperty('statusActive', '')
        self._addStringProperty('description', '')
        self._addStringProperty('conditions', '')
        self._addStringProperty('timeLeft', '')
        self._addArrayProperty('rewardList', Array())
        self._addNumberProperty('battlePassState')
        self._addResourceProperty('externalPath', R.invalid())
        return
