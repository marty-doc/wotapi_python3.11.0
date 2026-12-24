# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/player_info_model.py
from last_stand.gui.impl.gen.view_models.views.common.base_team_member_model import BaseTeamMemberModel

class PlayerInfoModel(BaseTeamMemberModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(PlayerInfoModel, self).__init__(properties=properties, commands=commands)
        return

    def getRespCount(self):
        return self._getNumber(11)

    def setRespCount(self, value):
        self._setNumber(11, value)
        return

    def _initialize(self):
        super(PlayerInfoModel, self)._initialize()
        self._addNumberProperty('respCount', 0)
        return
