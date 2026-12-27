# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/state_machine/state_helpers.py
from __future__ import absolute_import
import typing
from helpers import dependency
from one_time_gift.skeletons.gui.game_control import IOneTimeGiftController
from one_time_gift_common.one_time_gift_constants import BranchListType

@dependency.replace_none_kwargs(otgCtrl=IOneTimeGiftController)
def canReceiveRewards(_, otgCtrl=None):
    return otgCtrl.canReceiveBaseOTGRewards


@dependency.replace_none_kwargs(otgCtrl=IOneTimeGiftController)
def isNewbie(otgCtrl=None):
    return otgCtrl.isPlayerNewbie()


@dependency.replace_none_kwargs(otgCtrl=IOneTimeGiftController)
def isCollectorsCompensationReceived(_=None, otgCtrl=None):
    return otgCtrl.isCollectorsCompensationReceived()


@dependency.replace_none_kwargs(otgCtrl=IOneTimeGiftController)
def isFullListBranchReceived(_=None, otgCtrl=None):
    return otgCtrl.isFullListBranchReceived()


@dependency.replace_none_kwargs(otgCtrl=IOneTimeGiftController)
def isNewbieBranchReceived(otgCtrl=None):
    return otgCtrl.isNewbieBranchReceived()


@dependency.replace_none_kwargs(otgCtrl=IOneTimeGiftController)
def areAdditionalRewardsAvailable(_, otgCtrl=None):
    return not otgCtrl.isAdditionalRewardReceived()


@dependency.replace_none_kwargs(otgCtrl=IOneTimeGiftController)
def isNewbieListPurchased(_, otgCtrl=None):
    return otgCtrl.isBranchListPurchased(BranchListType.NEWBIE)


@dependency.replace_none_kwargs(otgCtrl=IOneTimeGiftController)
def isFullListPurchased(_, otgCtrl=None):
    return otgCtrl.isBranchListPurchased(BranchListType.ALL)


@dependency.replace_none_kwargs(otgCtrl=IOneTimeGiftController)
def getAvailabilityError(_=None, otgCtrl=None):
    return otgCtrl.getAvailabilityError()
