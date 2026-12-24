# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/premium_daily/premium_daily_mission_model.py
from gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.common.mission_base_model import MissionBaseModel

class PremiumDailyMissionModel(MissionBaseModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(PremiumDailyMissionModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsLocked(self):
        return self._getBool(11)

    def setIsLocked(self, value):
        self._setBool(11, value)
        return

    def _initialize(self):
        super(PremiumDailyMissionModel, self)._initialize()
        self._addBoolProperty('isLocked', False)
        return
