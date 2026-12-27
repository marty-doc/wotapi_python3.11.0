# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/uilogging/veh_skill_tree/logging_constants.py
from __future__ import absolute_import
from enum import Enum
FEATURE_VEH_SKILL_TREE = 'veh_skill_tree'
VEH_SKILL_TREE_SCREEN = 'tier_11_progression_screen'

class VehSkillTreeActions(str, Enum):
    CLICK = 'click'
    OPEN = 'open'
    CLOSE = 'close'


class VehSkillTreeItems(str, Enum):
    SKILL_TREE = 'skill_tree'
    RESEARCH_BUTTON = 'research_button'
