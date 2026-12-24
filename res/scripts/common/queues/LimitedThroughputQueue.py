# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/queues/LimitedThroughputQueue.py
from __future__ import absolute_import
from past.builtins import xrange
import BigWorld

class LimitedThroughputQueue:

    def __init__(self, actionsPerSecond, maxActionsPerBatch=1):
        self.__queue = []
        self.__actionsPerSecond = actionsPerSecond
        self.__maxActionsPerBatch = maxActionsPerBatch
        self.__timerID = 0
        return

    def scheduleAction(self, action):
        self.__queue.append(action)
        self._startJob()
        return

    def _startJob(self):
        if self.__timerID != 0:
            return
        self.__timerID = BigWorld.addTimer(self._job, 0, 1.0 / self.__maxActionsPerBatch)
        return

    def _stopJob(self):
        if self.__timerID == 0:
            return
        BigWorld.delTimer(self.__timerID)
        self.__timerID = 0
        return

    def _job(self, timerID, _=0):
        for _ in xrange(0, self.__actionsPerSecond // self.__maxActionsPerBatch):
            action = self.__queue.pop()
            action()
            if len(self.__queue) == 0:
                self._stopJob()
                break

        return

    @property
    def actionsPerSecond(self):
        return self.__actionsPerSecond
