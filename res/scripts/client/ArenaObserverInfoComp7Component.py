# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_core/scripts/client/ArenaObserverInfoComp7Component.py
from __future__ import absolute_import
import logging, BigWorld
_logger = logging.getLogger(__name__)

class ArenaObserverInfoComp7Component(BigWorld.DynamicScriptComponent):

    def __init__(self):
        super(ArenaObserverInfoComp7Component, self).__init__()
        _logger.debug('__init__')
        return

    def onDestroy(self):
        super(ArenaObserverInfoComp7Component, self).onDestroy()
        _logger.debug('onDestroy')
        return

    def setNested_vehiclesInfo(self, changePath, oldValue):
        return

    def setSlice_vehiclesInfo(self, changePath, oldValue):
        return

    def setNested_poiInfo(self, changePath, oldValue):
        return

    def setSlice_poiInfo(self, changePath, oldValue):
        return

    def setNested_teamBasesInfo(self, changePath, oldValue):
        return

    def setSlice_teamBasesInfo(self, changePath, oldValue):
        return
