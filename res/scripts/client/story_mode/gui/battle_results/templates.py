# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/battle_results/templates.py
from __future__ import absolute_import
from gui.battle_results.components import base
from gui.battle_results.components.common import ArenaDurationItem, ArenaDateTimeItem
from gui.battle_results.settings import BATTLE_RESULTS_RECORD as _RECORD
from story_mode.gui.battle_results.components import FinishResultItem, FinishReasonItem, MissionIdItem, VehicleNameItem, VehicleBlock, IsForceOnboardingItem, RewardsBlock, ProgressionInfoItem
_STORY_MODE_VO_META = base.DictMeta({'finishResult': '', 
   'finishReason': None, 
   'missionId': 1, 
   'isForceOnboarding': False, 
   'arenaDuration': '', 
   'arenaDateTime': '', 
   'vehicleName': '', 
   'vehicle': {}, 'rewards': {}, 'progressionInfo': {}})
_VEHICLE_VO_META = base.DictMeta({'deathReason': (-1), 
   'damageDealt': 0, 
   'kills': 0, 
   'damageAssisted': 0, 
   'damageBlockedByArmor': 0})
STORY_MODE_RESULTS_BLOCK = base.StatsBlock(_STORY_MODE_VO_META, '')
STORY_MODE_RESULTS_BLOCK.addNextComponent(FinishResultItem('finishResult', _RECORD.PERSONAL))
STORY_MODE_RESULTS_BLOCK.addNextComponent(FinishReasonItem('finishReason', _RECORD.PERSONAL))
STORY_MODE_RESULTS_BLOCK.addNextComponent(MissionIdItem('missionId', _RECORD.PERSONAL))
STORY_MODE_RESULTS_BLOCK.addNextComponent(IsForceOnboardingItem('isForceOnboarding', _RECORD.PERSONAL))
STORY_MODE_RESULTS_BLOCK.addNextComponent(ArenaDurationItem('arenaDuration', _RECORD.COMMON, 'duration'))
STORY_MODE_RESULTS_BLOCK.addNextComponent(ArenaDateTimeItem('arenaDateTime', _RECORD.COMMON, 'arenaCreateTime'))
STORY_MODE_RESULTS_BLOCK.addNextComponent(VehicleNameItem('vehicleName', _RECORD.PERSONAL))
STORY_MODE_RESULTS_BLOCK.addNextComponent(VehicleBlock(_VEHICLE_VO_META, 'vehicle'))
STORY_MODE_RESULTS_BLOCK.addNextComponent(RewardsBlock(base.ListMeta(), 'rewards'))
STORY_MODE_RESULTS_BLOCK.addNextComponent(ProgressionInfoItem('progressionInfo', _RECORD.PERSONAL))
