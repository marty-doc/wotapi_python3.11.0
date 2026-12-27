# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py
from __future__ import absolute_import

class BasePbhSubSystem(object):

    def __init__(self, readyCallback):
        self._readyCallback = readyCallback
        return

    def subscribe(self):
        raise NotImplementedError
        return

    def unsubscribe(self):
        raise NotImplementedError
        return

    def isReady(self):
        raise NotImplementedError
        return

    def startFlow(self):
        raise NotImplementedError
        return

    def stopFlow(self):
        raise NotImplementedError
        return

    def clear(self):
        self._readyCallback = None
        return
