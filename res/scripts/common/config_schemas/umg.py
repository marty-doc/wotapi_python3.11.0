# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/config_schemas/umg.py
from __future__ import absolute_import
from game_params_common.schema import GameParamsSchema
from dict2model import fields, models, schemas, validate
import typing

class WeightModel(models.Model):
    __slots__ = ('name', 'weight')

    def __init__(self, name, weight):
        super(WeightModel, self).__init__()
        self.name = name
        self.weight = weight
        return

    def _reprArgs(self):
        return ('name={}, weight={}').format(self.name, self.weight)


class WeightsModel(models.Model):
    __slots__ = ('weights', '_weightByName')

    def __init__(self, weights):
        super(WeightsModel, self).__init__()
        self.weights = weights
        self._weightByName = {p.name: p for p in self.weights}
        return

    def getWeightByName(self, name):
        return self._weightByName.get(name, None)

    def _reprArgs(self):
        return ('weights={}').format(self.weights)


_weightSchema = schemas.Schema[WeightModel](modelClass=WeightModel, fields={'name': (fields.String(deserializedValidators=validate.Length(minValue=2))), 
   'weight': (fields.Integer(deserializedValidators=validate.Range(0, 1000)))})
umgMissionsConfigSchema = GameParamsSchema[WeightsModel](gameParamsKey='umgMissions', modelClass=WeightsModel, fields={'weights': (fields.UniCapList(fieldOrSchema=_weightSchema, deserializedValidators=[
             validate.Length(minValue=1), validate.ValidateIterable([validate.IterableOfUnique('name')])]))})
umgEventsConfigSchema = GameParamsSchema[WeightsModel](gameParamsKey='umgEvents', modelClass=WeightsModel, fields={'weights': (fields.UniCapList(fieldOrSchema=_weightSchema, deserializedValidators=[
             validate.Length(minValue=1), validate.ValidateIterable([validate.IterableOfUnique('name')])]))})
