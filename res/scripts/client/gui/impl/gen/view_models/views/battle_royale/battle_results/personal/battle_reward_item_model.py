# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/battle_reward_item_model.py
from frameworks.wulf import ViewModel

class BattleRewardItemModel(ViewModel):
    __slots__ = ()
    XP = 'xp'
    CREDITS = 'credits'
    CRYSTALS = 'crystal'
    PROGRESSION_POINTS = 'progression'
    BATTLE_PASS_POINTS = 'battlePassPoints'
    BATTLE_ROYALE_COIN = 'brcoin'
    ST_PATRICK_COIN = 'stpcoin'
    BR_PROGRESSION_TOKEN = 'brProgressionToken'

    def __init__(self, properties=2, commands=0):
        super(BattleRewardItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getValue(self):
        return self._getNumber(1)

    def setValue(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(BattleRewardItemModel, self)._initialize()
        self._addStringProperty('type', '')
        self._addNumberProperty('value', 0)
        return
