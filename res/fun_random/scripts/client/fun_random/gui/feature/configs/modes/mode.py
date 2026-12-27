# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/feature/configs/modes/mode.py
from __future__ import absolute_import
import typing
from dict2model import fields, models, schemas
from fun_random.gui.feature.configs.modes.assets_pack import funModeAssetsPackConfigurationSchema
if typing.TYPE_CHECKING:
    from fun_random.gui.feature.configs.modes.assets_pack import FunModeAssetsPackConfigurationModel

class FunModeConfigurationModel(models.Model):
    __slots__ = ('assetsPack', )

    def __init__(self, assetsPack):
        super(FunModeConfigurationModel, self).__init__()
        self.assetsPack = assetsPack
        return


class FunModeCompositeConfigurationModel(models.Model):
    __slots__ = ('mode', )

    def __init__(self, mode):
        super(FunModeCompositeConfigurationModel, self).__init__()
        self.mode = mode
        return


funModeConfigurationSchema = schemas.Schema[FunModeConfigurationModel](fields={'assetsPack': (fields.Nested(schema=funModeAssetsPackConfigurationSchema, required=True))}, modelClass=FunModeConfigurationModel)
funModeCompositeConfigurationSchema = schemas.Schema[FunModeCompositeConfigurationModel](fields={'mode': (fields.Nested(schema=funModeConfigurationSchema, required=True))}, modelClass=FunModeCompositeConfigurationModel)
