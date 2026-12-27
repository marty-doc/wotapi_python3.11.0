# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/server_events/bonuses.py
from __future__ import absolute_import
import logging
from comp7_common_const import COMP7_WEEKLY_QUESTS_COMPLETE_TOKEN_REGEXP
from gui.Scaleform.locale.TOOLTIPS import TOOLTIPS
from gui.server_events.bonuses import TokensBonus
from gui.shared.utils.functions import makeTooltip
COMP7_TOKEN_WEEKLY_REWARD_NAME = 'comp7TokenWeeklyReward'
_logger = logging.getLogger(__name__)

class Comp7TokenWeeklyRewardBonus(TokensBonus):

    def __init__(self, name, value, isCompensation=False, ctx=None):
        super(Comp7TokenWeeklyRewardBonus, self).__init__(name, value, isCompensation, ctx)
        self._name = COMP7_TOKEN_WEEKLY_REWARD_NAME
        return

    def isShowInGUI(self):
        return False

    def getTooltip(self):
        header = TOOLTIPS.getAwardHeader(self.getName())
        body = TOOLTIPS.getAwardBody(self.getName())
        return makeTooltip(header or None, body or None)


def isComp7WeeklyQuestToken(tID):
    return COMP7_WEEKLY_QUESTS_COMPLETE_TOKEN_REGEXP.match(tID)
