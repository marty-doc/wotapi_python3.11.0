# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/common/grinch_progression_common/grinch_progression_constants.py
from __future__ import absolute_import
import constants
from enum import Enum
from constants_utils import ConstInjector

class Configs(Enum):
    GRINCH_PROGRESSION_CONFIG = 'grinch_progression_config'


class ProgressionStates(Enum):
    NOT_STARTED = 'not_started'
    FINISHED = 'finished'
    IN_PROGRESS = 'in_progress'
    OFF_CHAPTER = 'off_chapter'
    SUSPENDED = 'suspended'
    RESUME = 'resume'


class REQUEST_COOLDOWN(constants.REQUEST_COOLDOWN, ConstInjector):
    CMD_GP_OPEN_STEP = 3.0


class BATTLE_PROGRESS_CATEGORY(constants.BATTLE_PROGRESS_CATEGORY, ConstInjector):
    WR_RANDOM_QUESTS = 12
