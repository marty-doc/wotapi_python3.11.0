# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/config_schemas/oit_availability.py
from __future__ import absolute_import
from game_params_common.schema import GameParamsSchema
from dict2model import fields, models

class OitAvailabilityModel(models.Model):
    __slots__ = ('min', 'low', 'medium', 'high', 'ultra')

    def __init__(self, min, low, medium, high, ultra):
        super(OitAvailabilityModel, self).__init__()
        self.min = min
        self.low = low
        self.medium = medium
        self.high = high
        self.ultra = ultra
        return


oitAvailabilitySchema = GameParamsSchema[OitAvailabilityModel](gameParamsKey='oit_availability_config', modelClass=OitAvailabilityModel, fields={'min': (fields.Boolean(required=False, default=False)), 
   'low': (fields.Boolean(required=False, default=False)), 
   'medium': (fields.Boolean(required=False, default=False)), 
   'high': (fields.Boolean(required=False, default=False)), 
   'ultra': (fields.Boolean(required=False, default=False))})
