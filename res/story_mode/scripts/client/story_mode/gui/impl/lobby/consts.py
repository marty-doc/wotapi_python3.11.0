# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/impl/lobby/consts.py
from __future__ import absolute_import
from enum import IntEnum

class EntryPointStates(IntEnum):
    UNKNOWN = 0
    NEW_EVENT = 1
    TASKS_UNLOCKED = 2
