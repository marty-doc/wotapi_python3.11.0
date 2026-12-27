# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/tank_setup/__init__.py
from __future__ import absolute_import
from last_stand.gui.scaleform.genConsts.LS_CM_HANDLER_TYPE import LS_CM_HANDLER_TYPE
from last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable import LSHangarConsumableSlotContextMenu

def getContextMenuHandlers():
    return (
     (
      LS_CM_HANDLER_TYPE.TANK_SETUP_LS_HANGAR_CONSUMABLE_SLOT, LSHangarConsumableSlotContextMenu),)


def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()
