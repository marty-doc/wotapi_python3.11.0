# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/techtree_events.py
from __future__ import absolute_import
from Event import Event

class ITechTreeEventsListener(object):
    onEventsUpdated = None
    onSettingsChanged = None

    def init(self):
        raise NotImplementedError
        return

    def fini(self):
        raise NotImplementedError
        return

    @property
    def actions(self):
        raise NotImplementedError
        return

    def getUserName(self, actionID):
        raise NotImplementedError
        return

    def getVehicles(self, nationID=None):
        raise NotImplementedError
        return

    def setNationViewed(self, nationID):
        raise NotImplementedError
        return

    def getNations(self, unviewed=False, actionID=None):
        raise NotImplementedError
        return

    def getTimeTillEnd(self, actionID):
        raise NotImplementedError
        return

    def getFinishTime(self, actionID):
        raise NotImplementedError
        return

    def hasActiveAction(self, vehicleCD, nationID=None):
        raise NotImplementedError
        return

    def getActiveAction(self, vehicleCD=None, nationID=None):
        raise NotImplementedError
        return
