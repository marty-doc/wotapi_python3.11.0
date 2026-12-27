# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/common/mission_base_model.py
from frameworks.wulf import Array
from gui.impl.gen.view_models.common.missions.bonuses.bonus_model import BonusModel
from gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model import BaseQuestModel

class MissionBaseModel(BaseQuestModel):
    __slots__ = ()

    def __init__(self, properties=11, commands=0):
        super(MissionBaseModel, self).__init__(properties=properties, commands=commands)
        return

    def getBonuses(self):
        return self._getArray(10)

    def setBonuses(self, value):
        self._setArray(10, value)
        return

    @staticmethod
    def getBonusesType():
        return BonusModel

    def _initialize(self):
        super(MissionBaseModel, self)._initialize()
        self._addArrayProperty('bonuses', Array())
        return
