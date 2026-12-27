# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_interfaces.py
from __future__ import absolute_import

class IBustleFeedEventsLogic(object):
    onReloadTriggered = None

    def processReloadTriggered(self, shell, side, duration):
        raise NotImplementedError
        return


class IBustleFeedListenerLogic(object):

    def onReloadTriggered(self, shell, side, duration):
        return
