# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/common/BattleRoyaleConstants.py
from __future__ import absolute_import
CMD_BATTLE_ROYALE_OPERATE_BRCOIN = 21003
CMD_BATTLE_ROYALE_OPERATE_STPCOIN = 21004
CMD_BATTLE_ROYALE_SET_RATING = 21005
BATTLE_ROYALE_REPAIR_COST = 10000

class Currency(object):
    BRCOIN = 'brcoin'
    STPCOIN = 'stpcoin'
    ALL = {
     BRCOIN, STPCOIN}
