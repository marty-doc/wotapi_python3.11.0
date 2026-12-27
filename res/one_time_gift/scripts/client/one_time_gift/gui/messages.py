# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/messages.py
from __future__ import absolute_import
from gui import SystemMessages
from gui.impl import backport
from gui.impl.gen import R
from gui.shared.notifications import NotificationPriorityLevel
from helpers import dependency
from skeletons.gui.system_messages import ISystemMessages
from one_time_gift_common.one_time_gift_constants import OTG_ERROR_CODES

def pushOTGErrorNotificationFromCode(errStr):
    if errStr == OTG_ERROR_CODES.NOT_ACTIVE:
        pushOTGNotActiveErrorNotification()
    elif errStr == OTG_ERROR_CODES.REWARD_RECEIVED:
        pushOTGRewardReceivedErrorNotification()
    else:
        pushOTGNotAvailableErrorNotification()
    return


@dependency.replace_none_kwargs(systemMessages=ISystemMessages)
def pushOTGNotActiveErrorNotification(systemMessages=None):
    systemMessages.proto.serviceChannel.pushClientSysMessage(backport.text(R.strings.one_time_gift_messenger.serviceChannelMessages.eventEndedError.body()), SystemMessages.SM_TYPE.ErrorSimple, priority=NotificationPriorityLevel.MEDIUM)
    return


@dependency.replace_none_kwargs(systemMessages=ISystemMessages)
def pushOTGRewardReceivedErrorNotification(systemMessages=None):
    systemMessages.proto.serviceChannel.pushClientSysMessage(backport.text(R.strings.one_time_gift_messenger.serviceChannelMessages.rewardReceived.body()), SystemMessages.SM_TYPE.ErrorSimple, priority=NotificationPriorityLevel.MEDIUM)
    return


@dependency.replace_none_kwargs(systemMessages=ISystemMessages)
def pushOTGNotAvailableErrorNotification(systemMessages=None):
    systemMessages.proto.serviceChannel.pushClientSysMessage(backport.text(R.strings.one_time_gift_messenger.serviceChannelMessages.notAvailableError.body()), SystemMessages.SM_TYPE.ErrorSimple, priority=NotificationPriorityLevel.MEDIUM)
    return
