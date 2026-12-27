# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/clan_supply/clan_supply_helpers.py
import typing
from gui.impl.pub.notification_commands import WindowNotificationCommand
from helpers import dependency
from skeletons.gui.impl import INotificationWindowController

def showClanSupplyView(tabId=None, *args, **kwargs):
    from gui.impl.lobby.clan_supply.states import ClanSupplyState
    ClanSupplyState.goTo(tabId=tabId)
    return


@dependency.replace_none_kwargs(notificationMgr=INotificationWindowController)
def showClanSupplyRewardWindow(isElite, rewards, notificationMgr=None):
    from gui.impl.lobby.clan_supply.rewards_view import RewardsViewWindow
    window = RewardsViewWindow(isElite, rewards)
    notificationMgr.append(WindowNotificationCommand(window))
    return
