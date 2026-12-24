# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/persistent_data_cache_common/events.py
from __future__ import absolute_import
from Event import EventManager, SafeEvent

class DefaultPDCEventsDispatcher(object):
    __slots__ = ('onDataDeserialized', 'onCachedDataLoaded', 'onFailedToLoadCachedData',
                 'onCachedDataSaved', 'onFailedToSaveCachedData', '_manager', 'onCacheDataSavingStarted')

    def __init__(self):
        super(DefaultPDCEventsDispatcher, self).__init__()
        self._manager = EventManager()
        self.onDataDeserialized = SafeEvent(self._manager)
        self.onCachedDataLoaded = SafeEvent(self._manager)
        self.onFailedToLoadCachedData = SafeEvent(self._manager)
        self.onCacheDataSavingStarted = SafeEvent(self._manager)
        self.onCachedDataSaved = SafeEvent(self._manager)
        self.onFailedToSaveCachedData = SafeEvent(self._manager)
        return

    def fini(self):
        if self._manager:
            self._manager.clear()
            self._manager = None
        return
