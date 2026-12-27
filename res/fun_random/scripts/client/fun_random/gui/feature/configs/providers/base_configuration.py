# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/feature/configs/providers/base_configuration.py
from __future__ import absolute_import
import copy, typing, ResMgr, section2dict
from dict2model import schemas
from gui.shared.utils.functions import deepMergeDicts
from soft_exception import SoftException
if typing.TYPE_CHECKING:
    from dict2model import models
g_configurationsCache = {}

class FunBaseConfigurationProvider(object):
    _CONFIGURATION_SCHEMA = schemas.Schema({})
    _EMPTY_CONFIGURATION_PATH = ''

    def __init__(self, overridesPath, *args):
        configuration = copy.deepcopy(self.getConfigurationByPath(self._EMPTY_CONFIGURATION_PATH, overridesPath))
        deepMergeDicts(configuration, self._getRuntimeConfiguration(*args))
        self._configurationModel = self._CONFIGURATION_SCHEMA.deserialize(configuration)
        return

    @classmethod
    def initConfigurationsCache(cls):
        cls.getConfigurationByPath(cls._EMPTY_CONFIGURATION_PATH)
        return

    @classmethod
    def getConfigurationByPath(cls, configPath, overridesPath=''):
        global g_configurationsCache
        cacheKey = (
         configPath, overridesPath)
        if cacheKey in g_configurationsCache:
            return g_configurationsCache[cacheKey]
        else:
            section = ResMgr.openSection(configPath)
            if section is None:
                raise SoftException(('[FUN_RANDOM_CONFIGS] Cannot open or read config {}').format(configPath))
            configuration = section2dict.parse(section)
            deepMergeDicts(configuration, cls.getConfigurationByPath(overridesPath) if overridesPath else {})
            g_configurationsCache[cacheKey] = configuration
            ResMgr.purge(configPath, True)
            return configuration

    def getConfigurationModel(self):
        raise NotImplementedError
        return

    def _getRuntimeConfiguration(self, *args):
        raise NotImplementedError
        return
