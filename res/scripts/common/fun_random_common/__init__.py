# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/common/fun_random_common/__init__.py
from __future__ import absolute_import
import constants
from constants_utils import addArenaGuiTypesFromExtension, initSquadCommonTypes, addArenaBonusTypesFromExtension
from fun_random_common import fun_constants

def injectConsts(personality):
    addArenaGuiTypesFromExtension(fun_constants.ARENA_GUI_TYPE, personality)
    addArenaBonusTypesFromExtension(fun_constants.ARENA_BONUS_TYPE, personality)
    constants.INBATTLE_CONFIGS.append(fun_constants.FUN_GAME_PARAMS_KEY)
    return


def injectSquadConsts(personality):
    initSquadCommonTypes(fun_constants, personality)
    constants.INVITATION_TYPE.TYPES_WITH_EXTRA_DATA += (fun_constants.INVITATION_TYPE.FUN_RANDOM,)
    return
