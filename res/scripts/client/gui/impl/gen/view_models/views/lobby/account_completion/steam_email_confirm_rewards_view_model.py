# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/account_completion/steam_email_confirm_rewards_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model import ItemBonusModel

class SteamEmailConfirmRewardsViewModel(ViewModel):
    __slots__ = ('onClose', )

    def __init__(self, properties=1, commands=1):
        super(SteamEmailConfirmRewardsViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getBonuses(self):
        return self._getArray(0)

    def setBonuses(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getBonusesType():
        return ItemBonusModel

    def _initialize(self):
        super(SteamEmailConfirmRewardsViewModel, self)._initialize()
        self._addArrayProperty('bonuses', Array())
        self.onClose = self._addCommand('onClose')
        return
