# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/feature/configs/common/gamemode.py
from __future__ import absolute_import
from dict2model import fields, models, schemas

class GameModeConfigurationModel(models.Model):
    __slots__ = ('regularDevices', 'regularBoosters', 'regularShells', 'regularConsumables')

    def __init__(self, regularDevices, regularBoosters, regularShells, regularConsumables):
        super(GameModeConfigurationModel, self).__init__()
        self.regularDevices = regularDevices
        self.regularBoosters = regularBoosters
        self.regularShells = regularShells
        self.regularConsumables = regularConsumables
        return


gameModeConfigurationSchema = schemas.Schema[GameModeConfigurationModel](fields={'regularDevices': (fields.Boolean(required=True)), 
   'regularBoosters': (fields.Boolean(required=True)), 
   'regularShells': (fields.Boolean(required=True)), 
   'regularConsumables': (fields.Boolean(required=True))}, modelClass=GameModeConfigurationModel)
