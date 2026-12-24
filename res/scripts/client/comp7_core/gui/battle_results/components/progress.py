# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_core/scripts/client/comp7_core/gui/battle_results/components/progress.py
from __future__ import absolute_import
from gui.battle_results.components.progress import BattlePassProgressBlock
from gui.impl import backport
from gui.impl.gen import R
_POST_BATTLE_RES = R.strings.battle_pass.reward.postBattle

class Comp7CoreBattlePassProgressBlock(BattlePassProgressBlock):

    @staticmethod
    def _getDescription(progress):
        if progress.pointsAux:
            text = backport.text(_POST_BATTLE_RES.progress.pointsAux())
        else:
            text = backport.text(_POST_BATTLE_RES.comp7.progress())
        return text

    @staticmethod
    def _getProgressDiffTooltip(progress, chapterID):
        return backport.text(_POST_BATTLE_RES.comp7.progress.tooltip(), points=progress.getPointsDiff(chapterID))
