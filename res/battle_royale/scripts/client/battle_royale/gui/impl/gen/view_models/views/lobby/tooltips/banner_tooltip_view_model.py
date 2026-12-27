# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/banner_tooltip_view_model.py
from enum import Enum
from frameworks.wulf import ViewModel
from battle_royale.gui.impl.gen.view_models.views.lobby.views.battle_royale_event_model import BattleRoyaleEventModel

class PerformanceRisk(Enum):
    LOW = 'low'
    MEDIUM = 'medium'
    HIGH = 'high'


class BannerTooltipViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(BannerTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def eventInfo(self):
        return self._getViewModel(0)

    @staticmethod
    def getEventInfoType():
        return BattleRoyaleEventModel

    def getTime(self):
        return self._getNumber(1)

    def setTime(self, value):
        self._setNumber(1, value)
        return

    def getModeState(self):
        return self._getString(2)

    def setModeState(self, value):
        self._setString(2, value)
        return

    def getPerformanceRisk(self):
        return PerformanceRisk(self._getString(3))

    def setPerformanceRisk(self, value):
        self._setString(3, value.value)
        return

    def _initialize(self):
        super(BannerTooltipViewModel, self)._initialize()
        self._addViewModelProperty('eventInfo', BattleRoyaleEventModel())
        self._addNumberProperty('time', 0)
        self._addStringProperty('modeState', '')
        self._addStringProperty('performanceRisk', PerformanceRisk.HIGH.value)
        return
