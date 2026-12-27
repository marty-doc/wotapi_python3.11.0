# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/client/grinch_progression/account_helpers/grinch_cache_manager.py
from __future__ import absolute_import
import logging, typing
from shared_utils import CONST_CONTAINER
from shared_utils.account_helpers.diff_utils import synchronizeDicts
_logger = logging.getLogger(__name__)
PDATA_KEY = 'grinchProgression'
if typing.TYPE_CHECKING:
    from typing import Dict

class _SyncDataKeys(CONST_CONTAINER):
    PROGRESSION = 'progression'


class GrinchCacheManager(object):

    def __init__(self):
        self.__cache = {}
        return

    def onDisconnected(self):
        self.__cache.clear()
        return

    def synchronize(self, isFullSync, diff):
        if isFullSync:
            self.__cache.clear()
        itemDiff = diff.get(PDATA_KEY, None)
        _logger.debug('Syncing cache for key %s: %s', PDATA_KEY, itemDiff)
        if itemDiff is not None:
            synchronizeDicts(itemDiff, self.__cache)
        return

    def getProgression(self):
        return self.__cache.get(_SyncDataKeys.PROGRESSION, {})

    def isStepClaimed(self, chapterId, stepId):
        claimedDataInt = self.getProgression().get(chapterId, 0)
        return self.isChapterStepClaimed(claimedDataInt, stepId)

    def isChapterStepClaimed(self, chapterDataInt, stepId):
        return 1 << stepId & chapterDataInt != 0
