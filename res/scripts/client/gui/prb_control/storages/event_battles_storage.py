# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/prb_control/storages/event_battles_storage.py
from gui.prb_control.storages.local_storage import SessionStorage, ARENA_GUI_TYPE

class EventBattlesStorage(SessionStorage):
    _GUI_TYPE = ARENA_GUI_TYPE.EVENT_BATTLES
