# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/config_schemas/prefab_effects_availability.py
from __future__ import absolute_import
from game_params_common.schema import GameParamsSchema
from dict2model import fields, models

class PrefabEffectsAvailabilityModel(models.Model):
    __slots__ = ('enabled', 'switchEnabled')

    def __init__(self, enabled, switchEnabled):
        super(PrefabEffectsAvailabilityModel, self).__init__()
        self.enabled = enabled
        self.switchEnabled = switchEnabled
        return


prefabEffectsAvailabilitySchema = GameParamsSchema[PrefabEffectsAvailabilityModel](gameParamsKey='prefab_effects_availability_config', modelClass=PrefabEffectsAvailabilityModel, fields={'enabled': (fields.Boolean(required=False, default=True)), 
   'switchEnabled': (fields.Boolean(required=False, default=False))}, usedInReplay=True)
