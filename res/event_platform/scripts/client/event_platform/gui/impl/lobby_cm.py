# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: event_platform/scripts/client/event_platform/gui/impl/lobby_cm.py
from __future__ import absolute_import
from debug_utils import LOG_ERROR
from gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers import VehicleContextMenuHandler

class EPVehicleContextMenuHandler(VehicleContextMenuHandler):

    def __init__(self, cmProxy, ctx=None):
        LOG_ERROR('INIT -- EPVehicleContextMenuHandler')
        super(EPVehicleContextMenuHandler, self).__init__(cmProxy, ctx)
        return
