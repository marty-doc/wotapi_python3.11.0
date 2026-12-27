# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/__init__.py
from __future__ import absolute_import
from gui.impl.gen import R
from gui.shared.system_factory import registerGamefaceNotifications
from one_time_gift.gui.impl.lobby.reward_available_notification_view import RewardAvailableNotificationView

def getViewSettings():
    return ()


def getBusinessHandlers():
    return ()


def getContextMenuHandlers():
    return ()


OTG_REWARD_AVAILABLE_NOTIFICATION = 'OTGRewardAvailableNotification'
registerGamefaceNotifications({OTG_REWARD_AVAILABLE_NOTIFICATION: (
                                     R.views.one_time_gift.mono.lobby.reward_available_notification_view(), RewardAvailableNotificationView)})
