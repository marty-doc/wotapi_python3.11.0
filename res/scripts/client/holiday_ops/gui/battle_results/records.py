# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/battle_results/records.py
from __future__ import absolute_import

def registerHOReplayRecordMap():
    from gui.shared.system_factory import registerReplayRecordMap
    from holiday_ops_common.ho_constants import CURRENCY_RECORDS
    registerReplayRecordMap({'eventCreditsList_ho_battle##credits_gold': (CURRENCY_RECORDS.CREDITS), 
       'eventCreditsFactor100List_ho_battle##credits_gold': (CURRENCY_RECORDS.CREDITS_FACTOR), 
       'eventFreeXPList_ho_battle##xp_freeXP': (CURRENCY_RECORDS.FREE_XP), 
       'eventFreeXPFactor100List_ho_battle##xp_freeXP': (CURRENCY_RECORDS.FREE_XP_FACTOR), 
       'eventXPList_ho_battle##xp_freeXP': (CURRENCY_RECORDS.XP), 
       'eventXPFactor100List_ho_battle##xp_freeXP': (CURRENCY_RECORDS.XP_FACTOR)})
    return
