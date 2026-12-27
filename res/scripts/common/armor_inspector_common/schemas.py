# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/armor_inspector_common/schemas.py
from __future__ import absolute_import
from armor_inspector_common.models import ArmorInspectorConfigModel
from game_params_common.schema import GameParamsSchema
from dict2model import fields
armorInspectorConfigSchema = GameParamsSchema[ArmorInspectorConfigModel](gameParamsKey='armor_inspector_config', fields={'enabled': (fields.Boolean(required=True)), 
   'linkButtonURL': (fields.String(required=False, default=None)), 
   'disabledVehicle': (fields.UniCapList(fieldOrSchema=fields.String(required=True), required=False, default=list))}, modelClass=ArmorInspectorConfigModel)
