# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/common/fun_random_common/fun_constants_utils.py
from __future__ import absolute_import
from future.utils import viewvalues
from constants import QUEUE_TYPE
from constants_utils import addQueueTypesFromExtension
from fun_random_common.fun_constants import ARENA_GUI_TYPE, FunSubModeImpl, FunProgressionCondition

def addArenaGuiTypesFromExtensionToFunRange(extArenaGuiType):
    extraAttrs = extArenaGuiType.getExtraAttrs()
    extraValues = tuple(viewvalues(extraAttrs))
    ARENA_GUI_TYPE.FUN_RANDOM_RANGE += extraValues
    return


def addFunRandomSubModeImpl(extSubModeImpl, personality):
    extraAttrs = extSubModeImpl.getExtraAttrs()
    extraValues = tuple(viewvalues(extraAttrs))
    extSubModeImpl.inject(personality)
    FunSubModeImpl.ALL += extraValues
    return


def addFunProgressionConditions(extConditions, personality):
    extraAttrs = extConditions.getExtraAttrs()
    extraValues = tuple(viewvalues(extraAttrs))
    extConditions.inject(personality)
    FunProgressionCondition.ALL += extraValues
    return


def addFunRandomQueueTypesFromExtension(extQueueType, personality):
    extraAttrs = extQueueType.getExtraAttrs()
    extraValues = tuple(viewvalues(extraAttrs))
    QUEUE_TYPE.FUN_RANDOM_RANGE += extraValues
    addQueueTypesFromExtension(extQueueType, personality)
    return
