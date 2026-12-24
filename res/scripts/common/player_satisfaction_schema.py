# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/player_satisfaction_schema.py
from __future__ import absolute_import
from game_params_common.schema import GameParamsSchema
from constants import Configs
from dict2model import fields, models
from dict2model.schemas import Schema

class _InterfacesModel(models.Model):
    __slots__ = ('postbattle', 'spectatorMode')

    def __init__(self, postbattle, spectatorMode):
        super(_InterfacesModel, self).__init__()
        self.postbattle = postbattle
        self.spectatorMode = spectatorMode
        return

    def _reprArgs(self):
        return ('postbattle={}, spectatorMode={}').format(self.postbattle, self.spectatorMode)


_interfacesSchema = Schema[_InterfacesModel](fields={'postbattle': (fields.Boolean(required=False, default=False)), 
   'spectatorMode': (fields.Boolean(required=False, default=False))}, modelClass=_InterfacesModel, checkUnknown=True)

class PlayerSatisfactionConfigModel(models.Model):
    __slots__ = ('enabled', 'enabledInterfaces')

    def __init__(self, enabled, enabledInterfaces):
        super(PlayerSatisfactionConfigModel, self).__init__()
        self.enabled = enabled
        self.enabledInterfaces = enabledInterfaces
        return

    def _reprArgs(self):
        return ('enabled={}, enabledInterfaces={}').format(self.enabled, self.enabledInterfaces)


playerSatisfactionSchema = GameParamsSchema[PlayerSatisfactionConfigModel](gameParamsKey=Configs.PLAYER_SATISFACTION_CONFIG.value, fields={'enabled': (fields.Boolean(required=True)), 
   'enabledInterfaces': (fields.Nested(_interfacesSchema, required=True))}, modelClass=PlayerSatisfactionConfigModel, checkUnknown=True, usedInReplay=True)
