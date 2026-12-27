# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client_common/Login.py
from __future__ import absolute_import
import BigWorld
from PlayerEvents import g_playerEvents
from debug_utils import LOG_DEBUG

class PlayerLogin(BigWorld.Entity):

    def __init__(self):
        return

    def onBecomePlayer(self):
        return

    def onBecomeNonPlayer(self):
        return

    def onKickedFromServer(self, checkoutPeripheryID):
        LOG_DEBUG('onKickedFromServer', checkoutPeripheryID)
        g_playerEvents.onKickWhileLoginReceived(checkoutPeripheryID)
        return

    def receiveLoginQueueNumber(self, queueNumber):
        LOG_DEBUG('receiveLoginQueueNumber', queueNumber)
        g_playerEvents.onLoginQueueNumberReceived(queueNumber)
        return

    def handleKeyEvent(self, event):
        return False

    def setPeripheryRoutingGroup(self, peripheryRoutingGroup, availableHosts):
        g_playerEvents.onPeripheryRoutingGroupReceived(peripheryRoutingGroup, availableHosts)
        return


Login = PlayerLogin
