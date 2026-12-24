# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_info_model.py
from gui.impl.gen.view_models.views.lobby.battle_results.battle_info_model import BattleInfoModel

class RandomBattleInfoModel(BattleInfoModel):
    __slots__ = ()

    def __init__(self, properties=11, commands=0):
        super(RandomBattleInfoModel, self).__init__(properties=properties, commands=commands)
        return

    def getFinishReason(self):
        return self._getNumber(7)

    def setFinishReason(self, value):
        self._setNumber(7, value)
        return

    def getFinishReasonClarification(self):
        return self._getString(8)

    def setFinishReasonClarification(self, value):
        self._setString(8, value)
        return

    def getCommendationsReceived(self):
        return self._getNumber(9)

    def setCommendationsReceived(self, value):
        self._setNumber(9, value)
        return

    def getArenaGuiType(self):
        return self._getNumber(10)

    def setArenaGuiType(self, value):
        self._setNumber(10, value)
        return

    def _initialize(self):
        super(RandomBattleInfoModel, self)._initialize()
        self._addNumberProperty('finishReason', 0)
        self._addStringProperty('finishReasonClarification', '')
        self._addNumberProperty('commendationsReceived', 0)
        self._addNumberProperty('arenaGuiType', 0)
        return
