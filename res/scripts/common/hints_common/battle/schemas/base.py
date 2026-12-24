# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/hints_common/battle/schemas/base.py
from __future__ import absolute_import
import logging, typing
from dict2model import exceptions, fields, models, schemas, validate
from dict2model.extensions.battle_type import BattleTypesModel, BattleTypesSchema
from hints_common.battle.schemas.const import DEFAULT_PRIORITY, DEFAULT_COMPONENT, DEFAULT_SCOPE, RESERVED_SCOPES, MAX_PRIORITY
from py2to3 import patched_typing
if typing.TYPE_CHECKING:
    from dict2model.extensions.battle_type import BattleTypeModel
    from dict2model.types import ValidatorsType
_logger = logging.getLogger(__name__)

class SchemaDependentModel(models.Model):
    __slots__ = ()

    def prepare(self, schema, **kwargs):
        try:
            return self._prepare(schema, **kwargs)
        except exceptions.ValidationError:
            raise
        except Exception as error:
            raise exceptions.ValidationError(('Model preparation error: {}').format(error))

        return

    def _prepare(self, schema, **kwargs):
        return


class CommonHintPropsModel(BattleTypesModel):
    __slots__ = ('name', 'scope', 'component', 'unique', 'priority', 'skipOverlay',
                 '_uniqueName')

    def __init__(self, name, scope, component, unique, priority, skipOverlay, battleTypes):
        super(CommonHintPropsModel, self).__init__(battleTypes)
        self.name = name
        self.scope = scope
        self.component = component
        self.unique = unique
        self.priority = priority
        self.skipOverlay = skipOverlay
        self._uniqueName = ('{}.{}').format(scope, name) if scope else name
        return

    @property
    def uniqueName(self):
        return self._uniqueName

    def _reprArgs(self):
        return ('{}, name={}, component={}, unique={}, priority={}').format(super(CommonHintPropsModel, self)._reprArgs(), self.uniqueName, self.component, self.unique, self.priority)


class CommonHintContextModel(SchemaDependentModel):
    __slots__ = ('_ctx', )

    def __init__(self, *args, **kwargs):
        super(CommonHintContextModel, self).__init__(*args, **kwargs)
        self._ctx = {}
        return

    def create(self, data):
        return dict(self._ctx)

    def _prepare(self, schema, **kwargs):
        self._ctx = schema.serialize(self, silent=False)
        return

    def _reprArgs(self):
        return ('ctx={}').format(self._ctx)


HMCPropsType = typing.TypeVar('HMCPropsType', bound=CommonHintPropsModel)
HMCContextType = typing.TypeVar('HMCContextType', bound=CommonHintContextModel)

class CommonHintModel(SchemaDependentModel, patched_typing.Generic[(HMCPropsType, HMCContextType)]):
    __slots__ = ('props', 'context')

    def __init__(self, props, context):
        super(CommonHintModel, self).__init__()
        self.props = props
        self.context = context
        return

    @property
    def uniqueName(self):
        return self.props.uniqueName

    def validate(self, arenaBonusType, gameplayName, *args, **kwargs):
        return self.props.isSuitableForBattleType(arenaBonusType, gameplayName)

    def _prepare(self, schema, **kwargs):
        if self.context:
            self.context.prepare(schema.contextSchema, **kwargs)
        return

    def _reprArgs(self):
        return ('props={}, ctx={}').format(self.props, self.context)


HMCType = typing.TypeVar('HMCType', bound=CommonHintModel)

def validateCommonHintPropsModel(model):
    validate.ValidateIterable([validate.IterableOfUnique('arenaBonusType')])(model.battleTypes)
    return


class CommonHintPropsSchema(BattleTypesSchema[HMCPropsType]):
    __slots__ = ()

    def __init__(self, modelClass=CommonHintPropsModel, serializedValidators=None, deserializedValidators=None):
        super(CommonHintPropsSchema, self).__init__(fields={'name': (fields.String(required=True, deserializedValidators=validate.Length(minValue=1, maxValue=50))), 
           'scope': (fields.String(required=False, default=DEFAULT_SCOPE, deserializedValidators=[
                   validate.Length(minValue=1, maxValue=50),
                   validate.NoneOf(RESERVED_SCOPES)])), 
           'priority': (fields.Integer(required=False, default=DEFAULT_PRIORITY, deserializedValidators=validate.Range(minValue=0, maxValue=MAX_PRIORITY))), 
           'component': (fields.String(required=False, default=DEFAULT_COMPONENT, deserializedValidators=validate.Length(minValue=1, maxValue=50))), 
           'unique': (fields.Boolean(required=False, default=False)), 
           'skipOverlay': (fields.Boolean(required=False, default=False))}, checkUnknown=False, serializedValidators=serializedValidators, deserializedValidators=[
         validateCommonHintPropsModel] + validate.prepareValidators(deserializedValidators), modelClass=modelClass)
        return


commonHintPropsSchema = CommonHintPropsSchema()
commonHintContextSchema = schemas.Schema[CommonHintContextModel](fields={}, checkUnknown=False, modelClass=CommonHintContextModel)

class CommonHintSchema(schemas.Schema[HMCType]):
    __slots__ = ('propsSchema', 'contextSchema')

    def __init__(self, modelClass=CommonHintModel, propsSchema=None, contextSchema=None, serializedValidators=None, deserializedValidators=None):
        self.propsSchema = propsSchema or commonHintPropsSchema
        self.contextSchema = contextSchema or commonHintContextSchema
        super(CommonHintSchema, self).__init__(fields={'props': (fields.Nested(required=True, schema=self.propsSchema)), 
           'context': (fields.Nested(required=False, schema=self.contextSchema, default=None))}, checkUnknown=False, serializedValidators=serializedValidators, deserializedValidators=deserializedValidators, modelClass=modelClass)
        return
