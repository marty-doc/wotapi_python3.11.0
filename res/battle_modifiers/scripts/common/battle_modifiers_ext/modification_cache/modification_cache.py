# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/modification_cache.py
from __future__ import absolute_import
from collections import deque
from typing import Optional, Any

class ModificationCache(object):
    DEFAULT_LAYER_COUNT = 0
    __slots__ = ('_modifications', '_maxLayerCount', '_layerIdQueue')

    def __init__(self, layerCount=None):
        if layerCount is None:
            layerCount = self.DEFAULT_LAYER_COUNT
        self._modifications = {}
        self._maxLayerCount = layerCount
        self._layerIdQueue = deque()
        return

    def clear(self):
        self._modifications.clear()
        self._layerIdQueue.clear()
        return

    def _addLayer(self, layerId, initValue=None):
        if len(self._layerIdQueue) == self._maxLayerCount:
            del self._modifications[self._layerIdQueue.popleft()]
        self._layerIdQueue.append(layerId)
        self._modifications[layerId] = initValue
        return
