# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/uilogging/veh_skill_tree/logger.py
from __future__ import absolute_import
import typing
from uilogging.base.logger import MetricsLogger
from uilogging.veh_skill_tree.logging_constants import VehSkillTreeActions, VehSkillTreeItems, FEATURE_VEH_SKILL_TREE, VEH_SKILL_TREE_SCREEN
from wotdecorators import noexcept

class SkillTreeUILogger(MetricsLogger):

    def __init__(self):
        super(SkillTreeUILogger, self).__init__(FEATURE_VEH_SKILL_TREE)
        return

    def onSkillTreeOpened(self):
        self.log(action=VehSkillTreeActions.OPEN, item=VehSkillTreeItems.SKILL_TREE, parentScreen=VEH_SKILL_TREE_SCREEN)
        return

    def onSkillTreeClosed(self):
        self.log(action=VehSkillTreeActions.CLOSE, item=VehSkillTreeItems.SKILL_TREE, parentScreen=VEH_SKILL_TREE_SCREEN)
        return

    @noexcept
    def onNodesResearched(self, selectedNodeIDs):
        if selectedNodeIDs is not None:
            self.log(action=VehSkillTreeActions.CLICK, item=VehSkillTreeItems.RESEARCH_BUTTON, parentScreen=VEH_SKILL_TREE_SCREEN, info=str(len(selectedNodeIDs)))
        return
