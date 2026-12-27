# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/user_quests/quests_sorting.py
from __future__ import absolute_import
from gui.shared.system_factory import registerQuestsGroupSortingFunc
import typing
if typing.TYPE_CHECKING:
    from gui.server_events.event_items import Quest
WINTER_RAID_GROUP_ID = 'winter_raid'

def statusOrderedQuestsSortFunc(q):
    isAvailable, status = q.isAvailable()
    isCompleted = q.isCompleted()
    return (
     isAvailable and not isCompleted,
     not isCompleted,
     q.getPriority(),
     status == 'requirement',
     bool(status),
     q.getUserName())


def registerGrinchQuestsSorting():
    registerQuestsGroupSortingFunc(WINTER_RAID_GROUP_ID, statusOrderedQuestsSortFunc)
    return
