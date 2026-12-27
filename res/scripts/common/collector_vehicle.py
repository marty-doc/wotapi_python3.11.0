# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/collector_vehicle.py
from __future__ import absolute_import

class CollectorVehicleConsts(object):
    CONFIG_NAME = 'collector_vehicle_config'
    COLLECTOR_VEHICLES_TAG = 'collectorVehicle'
    COLLECTOR_MEDAL_PREFIX = 'collectorVehicle'
    IS_ENABLED = 'enabled'


class CollectorVehicleConfig(object):
    __slots__ = ('__config', )

    def __init__(self, config):
        self.__config = config
        return

    @property
    def isEnabled(self):
        return self.__config.get(CollectorVehicleConsts.IS_ENABLED, False)
