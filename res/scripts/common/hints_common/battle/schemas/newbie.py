# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/hints_common/battle/schemas/newbie.py
from __future__ import absolute_import
from dict2model import models, fields
from game_params_common.schema import GameParamsSchema

class NewbieBattleHintsConfigModel(models.Model):
    __slots__ = ('enabled', )

    def __init__(self, enabled):
        super(NewbieBattleHintsConfigModel, self).__init__()
        self.enabled = enabled
        return

    def _reprArgs(self):
        return ('enabled={}').format(self.enabled)


configSchema = GameParamsSchema[NewbieBattleHintsConfigModel](gameParamsKey='newbie_battle_hints_config', fields={'enabled': (fields.Boolean(required=True))}, modelClass=NewbieBattleHintsConfigModel)
