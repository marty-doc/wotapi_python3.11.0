# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/prb_control/storages/frontline_storage.py
from __future__ import absolute_import
from gui.prb_control.storages.local_storage import SessionStorage, ARENA_GUI_TYPE

class FrontLineStorage(SessionStorage):
    _GUI_TYPE = ARENA_GUI_TYPE.EPIC_BATTLE
