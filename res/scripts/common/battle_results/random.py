# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/battle_results/random.py
from __future__ import absolute_import
from battle_results.battle_results_constants import BATTLE_RESULT_ENTRY_TYPE as ENTRY_TYPE
from constants import PlayerSatisfactionRating as Rating
BATTLE_RESULTS = [
 (
  'avatarPlayerSatisfactionRating', tuple, (int(Rating.NONE), 0.0), None, 'skip', ENTRY_TYPE.ACCOUNT_SELF)]
