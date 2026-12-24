# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_maintenance.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.meta.MaintenanceComponentMeta import MaintenanceComponentMeta
import Event

class EventBoardsMaintenance(MaintenanceComponentMeta):

    def __init__(self):
        super(EventBoardsMaintenance, self).__init__()
        self.onRefresh = Event.Event()
        return

    def refresh(self):
        self.onRefresh()
        return
