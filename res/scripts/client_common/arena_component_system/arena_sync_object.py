# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client_common/arena_component_system/arena_sync_object.py
from __future__ import absolute_import
from collections import defaultdict
from future.utils import viewitems
from debug_utils import LOG_ERROR
from shared_utils.account_helpers.diff_utils import synchronizeDicts

class AttributeDict(dict):

    def __getattr__(self, item):
        try:
            return self[item]
        except KeyError:
            LOG_ERROR('sync data object has no key: ', item)
            return

        return


class ArenaSyncObject(object):
    EVENT_TYPE_DELIMITER = '.'

    def __init__(self):
        self.__cache = AttributeDict()
        self.__callbacks = defaultdict(list)
        return

    def __getattr__(self, item):
        try:
            return self.__cache[item]
        except KeyError:
            LOG_ERROR('sync data object has no key: ', item)
            return

        return

    def synchronize(self, isFullSync, diff):
        if isFullSync:
            self.__cache.clear()
        changeList = {}
        changeList[''] = diff
        synchronizeDicts(diff, self.__cache, '', changeList, AttributeDict)
        self.__processChangeList(changeList)
        return

    def addCallback(self, syncEntryID, callback):
        if callback not in self.__callbacks:
            self.__callbacks[callback] = []
        if syncEntryID not in self.__callbacks[callback]:
            self.__callbacks[callback].append(syncEntryID)
        if not syncEntryID:
            if self.__cache:
                callback(self.__cache)
        else:
            entry = self.__cache.get(syncEntryID)
            if entry is not None:
                callback(entry)
        return

    def removeCallback(self, syncEntryID, callback):
        if callback in self.__callbacks:
            if syncEntryID in self.__callbacks[callback]:
                self.__callbacks[callback].remove(syncEntryID)
            if not self.__callbacks[callback]:
                del self.__callbacks[callback]
        return

    def getData(self, key):
        keyList = key.split(self.EVENT_TYPE_DELIMITER)
        if not keyList:
            return None
        else:
            cache = self.__cache
            for item in keyList:
                cache = getattr(cache, item)

            return cache

    def __processChangeList(self, changeList):
        for handler, diffpaths in viewitems(self.__callbacks):
            for diffpath in diffpaths:
                isFire, args = self.__processDiffPath(diffpath, changeList)
                if isFire:
                    handler(args)
                    break

        return

    def __processDiffPath(self, diffpath, changeList):
        diff_ptr = changeList
        if diffpath not in diff_ptr:
            return (False, None)
        else:
            return (
             True, diff_ptr[diffpath])
