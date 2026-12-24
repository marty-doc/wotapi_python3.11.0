# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/common/story_mode_common/battle_results/story_mode.py
from __future__ import absolute_import
from battle_results.battle_results_constants import BATTLE_RESULT_ENTRY_TYPE as ENTRY_TYPE
from story_mode_common.story_mode_constants import MissionId
BATTLE_RESULTS = [
 (
  'missionId', int, MissionId.UNDEFINED, None, 'skip', ENTRY_TYPE.ACCOUNT_SELF),
 (
  'isForceOnboarding', bool, False, None, 'skip', ENTRY_TYPE.ACCOUNT_SELF),
 (
  'rewards', None, None, None, 'skip', ENTRY_TYPE.ACCOUNT_SELF),
 (
  'progressionInfo', None, None, None, 'skip', ENTRY_TYPE.ACCOUNT_SELF)]
