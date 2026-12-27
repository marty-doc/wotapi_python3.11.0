# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/shop.py
from __future__ import absolute_import
from constants_utils import ConstInjector
from gui.shop import GoldPurchaseReason, showBuyGoldWebOverlay, Source

def _getParams(reason, price, itemId=None):
    params = {'reason': reason, 
       'goldPrice': price, 
       'source': (Source.EXTERNAL)}
    if itemId is not None:
        params['itemId'] = itemId
    return params


def registerShopBuyGold(personality):
    HOGoldPurchaseReason.inject(personality)
    return


class HOGoldPurchaseReason(GoldPurchaseReason, ConstInjector):
    _const_type = str
    SACK = 'sack'
    PET = 'pet'
    MASTERY_REWARD = 'mastery_reward'


def showBuyGoldForSack(fullPrice):
    showBuyGoldWebOverlay(_getParams(HOGoldPurchaseReason.SACK, fullPrice))
    return


def showBuyGoldForPet(fullPrice):
    showBuyGoldWebOverlay(_getParams(HOGoldPurchaseReason.PET, fullPrice))
    return


def showBuyGoldForMasteryReward(fullPrice):
    showBuyGoldWebOverlay(_getParams(HOGoldPurchaseReason.MASTERY_REWARD, fullPrice))
    return
