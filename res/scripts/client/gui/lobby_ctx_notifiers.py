# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/lobby_ctx_notifiers.py
from __future__ import absolute_import
from collections import namedtuple
from gui import SystemMessages
from gui.impl import backport
from gui.shared.notifications import NotificationPriorityLevel
NotifySysMessages = namedtuple('NotifySysMessages', 'resID, priority, type')
NotifySysMessages.__new__.__defaults__ = (
 None, NotificationPriorityLevel.MEDIUM, SystemMessages.SM_TYPE.Information)

class BaseNotifier(object):
    __slots__ = ()

    def getPath(self):
        raise NotImplementedError
        return


class SimpleSysMessageNotifier(BaseNotifier):
    __slots__ = ('__states', '__path')

    def __init__(self, path, states):
        self.__path = path
        self.__states = states
        return

    def __call__(self, nextValue, currentValue):
        if (currentValue, nextValue) in self.__states:
            msg = self.__states[(currentValue, nextValue)]
            SystemMessages.pushMessage(backport.text(msg.resID), priority=msg.priority, type=msg.type)
        return

    def getPath(self):
        return self.__path
