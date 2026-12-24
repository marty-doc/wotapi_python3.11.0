# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/common/last_stand_common/battle_results/ls_results.py
from __future__ import absolute_import
from battle_results.battle_results_constants import BATTLE_RESULT_ENTRY_TYPE as ENTRY_TYPE
BATTLE_RESULTS = [
 (
  'ls_phase', int, 0, None, 'skip', ENTRY_TYPE.VEHICLE_SELF),
 (
  'ls_phasesCount', int, 0, None, 'skip', ENTRY_TYPE.VEHICLE_SELF),
 (
  'ls_progressPoints', tuple, (0, 0), None, 'skip', ENTRY_TYPE.VEHICLE_ALL),
 (
  'ls_obelisksCountByPhase', list, [], None, 'skip', ENTRY_TYPE.VEHICLE_ALL),
 (
  'ls_teamFightPlace', int, -1, None, 'skip', ENTRY_TYPE.VEHICLE_ALL),
 (
  'ls_respawnCount', int, 0, None, 'skip', ENTRY_TYPE.VEHICLE_ALL),
 (
  'ls_prevBestMissionsCount', int, 0, None, 'skip', ENTRY_TYPE.VEHICLE_SELF),
 (
  'ls_has_vehicle_daily_bonuses', int, 0, None, 'skip', ENTRY_TYPE.VEHICLE_SELF),
 (
  'ls_completedDifficultyMissions', list, [], None, 'skip', ENTRY_TYPE.VEHICLE_ALL),
 (
  'ls_killsByTeam', int, 0, None, 'skip', ENTRY_TYPE.SERVER),
 (
  'ls_pickedUpSouls', int, 0, None, 'skip', ENTRY_TYPE.SERVER),
 (
  'ls_phasesCompleted', int, 0, None, 'skip', ENTRY_TYPE.SERVER),
 (
  'ls_kafkaVehStats', dict, {}, None, 'skip', ENTRY_TYPE.SERVER),
 (
  'ls_kafkaAvatarStats', dict, {}, None, 'skip', ENTRY_TYPE.SERVER)]
