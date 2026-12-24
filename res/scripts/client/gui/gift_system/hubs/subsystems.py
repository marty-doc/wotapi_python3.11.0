# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/gift_system/hubs/subsystems.py
import typing
if typing.TYPE_CHECKING:
    from gui.gift_system.constants import GiftMessageType
    from helpers.server_settings import GiftEventConfig

class BaseHubSubsystem(object):
    __slots__ = ('_settings', )

    def __init__(self, eventSettings):
        super(BaseHubSubsystem, self).__init__()
        self._settings = eventSettings
        return

    def destroy(self):
        return

    def reset(self):
        return

    def updateSettings(self, eventSettings):
        self._settings = eventSettings
        return


class BaseMessegesDelayer(BaseHubSubsystem):
    __slots__ = ('_msgQueue', '_msgHandlers')

    def __init__(self, eventSettings):
        super(BaseMessegesDelayer, self).__init__(eventSettings)
        self._msgHandlers = {}
        self._msgQueue = []
        return

    def destroy(self):
        self._clearMessagesQueue()
        self._msgHandlers.clear()
        super(BaseMessegesDelayer, self).destroy()
        return

    def isMessagesEnabled(self):
        raise NotImplementedError
        return

    def isMessagesSuspended(self, *args, **kwargs):
        raise NotImplementedError
        return

    def addToQueue(self, msgType, msgData):
        self._msgQueue.append((msgType, msgData))
        return

    def _clearMessagesQueue(self):
        del self._msgQueue[:]
        return

    def _processMessagesQueue(self):
        for msgType, msgData in ((mType, mData) for mType, mData in self._msgQueue if mType in self._msgHandlers):
            self._msgHandlers[msgType](msgData)

        self._clearMessagesQueue()
        return
