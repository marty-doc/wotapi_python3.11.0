# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: resource_well/scripts/client/resource_well/notification/__init__.py
from __future__ import absolute_import
from gui.shared.system_factory import registerNotificationsActionsHandlers, registerNotificationsListeners
from resource_well.notification.actions_handlers import OpenResourceWellProgressionStartWindow, OpenResourceWellProgressionWindow
from resource_well.notification.listeners import ResourceWellListener

def registerResourceWellNotifications():
    registerNotificationsListeners((ResourceWellListener,))
    registerNotificationsActionsHandlers((
     OpenResourceWellProgressionStartWindow, OpenResourceWellProgressionWindow))
    return
