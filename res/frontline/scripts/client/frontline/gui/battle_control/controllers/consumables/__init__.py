# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/__init__.py
from __future__ import absolute_import
from constants import ARENA_BONUS_TYPE
from frontline.gui.battle_control.controllers.consumables import epic_equipment_ctrl

def registerFLEquipmentController():
    from gui.battle_control.controllers.consumables import extendEquipmentController
    extendEquipmentController({(ARENA_BONUS_TYPE.EPIC_BATTLE): (epic_equipment_ctrl.EpicEquipmentsController)}, {(ARENA_BONUS_TYPE.EPIC_BATTLE): (epic_equipment_ctrl.EpicReplayEquipmentController)})
    return
