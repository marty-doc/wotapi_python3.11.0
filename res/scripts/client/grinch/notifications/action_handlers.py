# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/notifications/action_handlers.py
from __future__ import absolute_import
from helpers import dependency
from notification.actions_handlers import NavigationDisabledActionHandler
from notification.settings import NOTIFICATION_TYPE
from grinch.skeletons.battle_controller import IGrinchController

@dependency.replace_none_kwargs(ctrl=IGrinchController)
def _switchGrinch(ctrl=None):
    ctrl.selectMode()
    return


class GrinchSwitchPrbActionHandler(NavigationDisabledActionHandler):

    def doAction(self, model, entityID, action):
        _switchGrinch()
        return

    @classmethod
    def getNotType(cls):
        return NOTIFICATION_TYPE.MESSAGE

    @classmethod
    def getActions(cls):
        return ('grinchSwitchPrb', )
