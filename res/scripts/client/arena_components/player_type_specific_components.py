# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/arena_components/player_type_specific_components.py
from __future__ import absolute_import
from arena_components.epic_battle_player_data_component import EpicBattlePlayerDataComponent
from arena_components.player_data_component import PlayerDataComponent
from arena_components.advanced_chat_component import AdvancedChatComponent
from arena_component_system.epic_sector_warning_component import EpicSectorWarningComponent
from arena_component_system.arena_equipment_component import ArenaEquipmentComponent
from arena_component_system.overtime_component import OvertimeComponent
from gui.shared.system_factory import collectAdvancedChatComponent

def getPlayerTypeSpecificComponentsForEpicRandom():
    return {'playerDataComponent': PlayerDataComponent}


def getPlayerTypeSpecificComponentsForEpicBattle():
    return {'playerDataComponent': EpicBattlePlayerDataComponent, 
       'sectorWarningComponent': EpicSectorWarningComponent, 
       'overtimeComponent': OvertimeComponent}


def getDefaultComponents(bonusType):
    return {'arenaEquipmentComponent': ArenaEquipmentComponent, 
       'advancedChatComponent': (collectAdvancedChatComponent(bonusType) or AdvancedChatComponent)}
