# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/server_events/event_helpers.py
from __future__ import absolute_import
from holiday_ops.gui.server_events.events_constants import CELEBRITY_QUESTS_PREFIX

def isCelebrityQuest(eventID):
    return eventID and eventID.startswith(CELEBRITY_QUESTS_PREFIX)
