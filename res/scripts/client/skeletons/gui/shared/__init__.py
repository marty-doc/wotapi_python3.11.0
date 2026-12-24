# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/shared/__init__.py
from __future__ import absolute_import
from Event import Event
from skeletons.gui.shared.utils import IItemsRequester, requesters

class IItemsCache(requesters.IRequester):
    onSyncStarted = None
    onSyncCompleted = None
    onPMSyncCompleted = None

    @property
    def waitForSync(self):
        raise NotImplementedError
        return

    @property
    def items(self):
        raise NotImplementedError
        return

    @property
    def compatVehiclesCache(self):
        raise NotImplementedError
        return

    def init(self):
        raise NotImplementedError
        return

    def fini(self):
        raise NotImplementedError
        return

    def update(self, updateReason, diff=None, notify=True, callback=None):
        raise NotImplementedError
        return

    def onDisconnected(self):
        raise NotImplementedError
        return
