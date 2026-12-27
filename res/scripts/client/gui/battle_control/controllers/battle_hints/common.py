# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/controllers/battle_hints/common.py
from __future__ import absolute_import
import logging
from hints_common.battle.schemas.const import MAX_PRIORITY
DEFAULT_LOGGER_NAME = 'BattleHints'
HIGHEST_PRIORITY = MAX_PRIORITY + 1
HIDE_ANIMATION_TIMEOUT = 2.0
QUEUE_HINTS_MAX_SIZE = 200

def getLogger(*names):
    return logging.getLogger(('{}').format((':').join((DEFAULT_LOGGER_NAME,) + names)))
