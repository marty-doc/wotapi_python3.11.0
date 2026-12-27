# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/notification/AlertController.py
from __future__ import absolute_import
import Event
from adisp import adisp_process
from gui import DialogsInterface
from gui.Scaleform.daapi.view.dialogs.SystemMessageMeta import SystemMessageMeta
from notification.BaseMessagesController import BaseMessagesController

class AlertController(BaseMessagesController):

    def __init__(self, model):
        BaseMessagesController.__init__(self, model)
        self.__actualDisplayingAlerts = 0
        self.onAllAlertsClosed = Event.Event()
        return

    @adisp_process
    def showAlertMessage(self, notification):
        self.__actualDisplayingAlerts += 1
        yield DialogsInterface.showDialog(SystemMessageMeta(notification))
        self.__actualDisplayingAlerts -= 1
        if self.__actualDisplayingAlerts == 0:
            self.onAllAlertsClosed()
        return

    def isAlertShowing(self):
        return self.__actualDisplayingAlerts > 0
