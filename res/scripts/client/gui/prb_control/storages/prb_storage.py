# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/prb_control/storages/prb_storage.py
from gui.prb_control.storages.local_storage import LocalStorage

class TrainingStorage(LocalStorage):
    __slots__ = ('arenaGuiType', 'isObserver')

    def __init__(self):
        super(TrainingStorage, self).__init__()
        self.arenaGuiType = None
        self.isObserver = False
        return

    def clear(self):
        self.arenaGuiType = None
        self.isObserver = False
        return

    def suspend(self):
        self.clear()
        return
