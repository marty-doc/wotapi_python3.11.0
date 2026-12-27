# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_user_status_model.py
from gui.impl.gen.view_models.common.account_model import AccountModel
from gui.impl.gen.view_models.views.lobby.battle_results.user_status_model import UserStatusModel

class RandomUserStatusModel(UserStatusModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(RandomUserStatusModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def killer(self):
        return self._getViewModel(3)

    @staticmethod
    def getKillerType():
        return AccountModel

    def _initialize(self):
        super(RandomUserStatusModel, self)._initialize()
        self._addViewModelProperty('killer', AccountModel())
        return
