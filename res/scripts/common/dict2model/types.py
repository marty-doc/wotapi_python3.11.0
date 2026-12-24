# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/dict2model/types.py
from __future__ import absolute_import
import typing
from dict2model.models import Model
from dict2model.validate import Validator
_ModelClassType = typing.TypeVar('_ModelClassType', bound=typing.Type[Model])
SchemaModelClassesType = typing.Union[(_ModelClassType, typing.Type[typing.Dict])]
ValidatorType = typing.Union[(Validator, typing.Callable[([typing.Any], typing.Any)])]
ValidatorsType = typing.Optional[typing.Union[(ValidatorType, typing.List[ValidatorType])]]
TFilterParams = typing.Optional[typing.Any]
TFilter = typing.Callable[([TFilterParams], bool)]
