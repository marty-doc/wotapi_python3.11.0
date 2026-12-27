# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/params_schemas/veh_playlists_schema.py
from __future__ import absolute_import
from game_params_common.schema import GameParamsSchema
from constants import Configs
from dict2model import models, fields as d2mfields

class VehPlaylistsConfigModel(models.Model):
    __slots__ = ('isVehPlaylistsEnabled', )

    def __init__(self, isVehPlaylistsEnabled):
        super(VehPlaylistsConfigModel, self).__init__()
        self.isVehPlaylistsEnabled = isVehPlaylistsEnabled
        return


vehPlaylistsConfigSchema = GameParamsSchema[VehPlaylistsConfigModel](gameParamsKey=Configs.VEH_PLAYLISTS_CONFIG.value, fields={'isVehPlaylistsEnabled': (d2mfields.Boolean())}, modelClass=VehPlaylistsConfigModel, checkUnknown=True)
