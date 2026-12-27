# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/prb_control/entities/base/pre_queue/listener.py
from gui.prb_control.entities.base.listener import IPrbListener

class IPreQueueListener(IPrbListener):

    def onEnqueued(self, queueType, *args):
        return

    def onDequeued(self, queueType, *args):
        return

    def onEnqueueError(self, queueType, *args):
        return

    def onKickedFromQueue(self, queueType, *args):
        return

    def onKickedFromArena(self, queueType, *args):
        return

    def onArenaJoinFailure(self, queueType, *args):
        return

    def onPreQueueSettingsChanged(self, diff):
        return
