# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/missions/premium_mission_model.py
from gui.impl.gen.view_models.common.missions.quest_model import QuestModel

class PremiumMissionModel(QuestModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(PremiumMissionModel, self).__init__(properties=properties, commands=commands)
        return

    def getIcon(self):
        return self._getString(11)

    def setIcon(self, value):
        self._setString(11, value)
        return

    def _initialize(self):
        super(PremiumMissionModel, self)._initialize()
        self._addStringProperty('icon', '')
        return
