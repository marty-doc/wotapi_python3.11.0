# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/messenger/m_constants.py
from __future__ import absolute_import
from constants_utils import ConstInjector
from messenger import m_constants

class SCH_CLIENT_MSG_TYPE(m_constants.SCH_CLIENT_MSG_TYPE, ConstInjector):
    HO_EVENT_BUTTON_MESSAGE = 501
    HO_RESOURCES_CONVERTED_MESSAGE = 502
    HO_GUEST_QUEST_COMPLETED_MESSAGE = 503
    HO_COLLECTING_MESSAGE = 504
    HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE = 507
    HO_COLLECTION_REWARD_MESSAGE = 508
    HO_SACK_BOUGHT_MESSAGE = 511
    MASTERY_PURCHASED_MESSAGE = 512
    SACK_BUNDLE_REWARDS_MESSAGE = 513
