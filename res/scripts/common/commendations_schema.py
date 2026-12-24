# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/commendations_schema.py
from __future__ import absolute_import
from game_params_common.base_manager import GameParamsSchema
from constants import Configs
from dict2model import models, fields as d2mfields

class CommendationsConfigModel(models.Model):
    __slots__ = ('isLiveTagsEnabled', 'isCommendationsEnabled')

    def __init__(self, isLiveTagsEnabled, isCommendationsEnabled):
        super(CommendationsConfigModel, self).__init__()
        self.isCommendationsEnabled = isCommendationsEnabled
        self.isLiveTagsEnabled = isLiveTagsEnabled
        return


commendationsConfigSchema = GameParamsSchema[CommendationsConfigModel](gameParamsKey=Configs.COMMENDATIONS_CONFIG.value, fields={'isLiveTagsEnabled': (d2mfields.Boolean()), 
   'isCommendationsEnabled': (d2mfields.Boolean())}, modelClass=CommendationsConfigModel, checkUnknown=True, usedInReplay=True)
