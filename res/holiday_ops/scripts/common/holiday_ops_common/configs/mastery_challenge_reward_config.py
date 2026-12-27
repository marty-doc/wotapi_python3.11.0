# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/common/holiday_ops_common/configs/mastery_challenge_reward_config.py
from __future__ import absolute_import
import typing
from holiday_ops_common.settings import MasteryChallengeRewardConsts
if typing.TYPE_CHECKING:
    from typing import Dict

class MasteryChallengeRewardConfig(object):
    __slots__ = ('_config', )

    def __init__(self, config):
        self._config = config
        return

    def getPrice(self):
        return self._config.get(MasteryChallengeRewardConsts.PRICE, {})

    def isPurchasable(self):
        return self._config.get(MasteryChallengeRewardConsts.PURCHASABLE, False)
