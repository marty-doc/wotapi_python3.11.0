# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/shared/wdr_reward_helper.py
from __future__ import absolute_import
import logging
from adisp import adisp_process
from helpers import dependency
from one_time_gift.skeletons.gui.game_control import IOneTimeGiftController
from one_time_gift.gui.shared import event_dispatcher as otg_event_dispatcher, processors as otg_processors
from one_time_gift_common.one_time_gift_constants import BranchListType
from one_time_gift.gui.messages import pushOTGErrorNotificationFromCode
_logger = logging.getLogger(__name__)

class WDRRewardHelper(object):
    __otgCtrl = dependency.descriptor(IOneTimeGiftController)

    def process(self):
        if self.__otgCtrl.isBranchListPurchased(BranchListType.ALL):
            self.__processWDRCompensation()
        else:
            self.__processWDRBranchSelection()
        return

    def __processWDRBranchSelection(self):
        otg_event_dispatcher.showWDRBranchSelectionWindow(onConfirmCallback=self.__onWDRBranchReceived, onCloseCallback=self.__onWDRBranchSelectionClosed, onErrorCallback=self.__onWDRBranchRequestError)
        return

    def __onWDRBranchReceived(self, *args, **kwargs):
        _logger.info('__onWDRBranchReceived, %s, %s', args, kwargs)
        rewards = kwargs.get('rewards')
        if rewards:
            otg_event_dispatcher.showWDRBranchRewardWindow(rewards=rewards, onCloseCallback=self.__exitWDRFlow)
            return
        self.__exitWDRFlow()
        return

    def __onWDRBranchSelectionClosed(self, *args, **kwargs):
        _logger.debug('__onWDRBranchSelectionClosed, %s, %s', args, kwargs)
        self.__exitWDRFlow()
        return

    def __onWDRBranchRequestError(self, *args, **kwargs):
        _logger.info('__onWDRBranchRequestError, %s, %s', args, kwargs)
        otg_event_dispatcher.closeOneTimeGiftWindow()
        errStr = kwargs.get('error')
        pushOTGErrorNotificationFromCode(errStr)
        return

    def __processWDRCompensation(self):
        otg_event_dispatcher.processWDRCompensation(self.__requestWDRCompensation)
        return

    @adisp_process
    def __requestWDRCompensation(self):
        result = yield otg_processors.OneTimeGiftWDRCompensationProcessor().request()
        if result.success:
            otg_event_dispatcher.showWDRCompensationWindow(rewards=result.auxData, onCloseCallback=self.__onWDRCompensationScreenClosed)
        else:
            self.__onWDRCompensationRequestError(error=result.userMsg)
        return

    def __onWDRCompensationScreenClosed(self, *args, **kwargs):
        _logger.info('__onWDRCompensationScreenClosed, %s, %s', args, kwargs)
        self.__exitWDRFlow()
        return

    def __onWDRCompensationRequestError(self, *args, **kwargs):
        _logger.info('__onWDRCompensationRequestError, %s, %s', args, kwargs)
        otg_event_dispatcher.closeOneTimeGiftWindow()
        errStr = kwargs.get('error')
        pushOTGErrorNotificationFromCode(errStr)
        return

    def __exitWDRFlow(self, *_, **__):
        if self.__otgCtrl.isSimplifiedOtg() or not self.__otgCtrl.canReceiveBaseOTGRewards:
            otg_event_dispatcher.closeOneTimeGiftWindow()
            return
        self.__otgCtrl.enterOTGStateMachine()
        return
