# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/ui_logging.py
from __future__ import absolute_import
import typing
if typing.TYPE_CHECKING:
    from uilogging.types import FeatureType, GroupType, ActionType, LogLevelType

class IUILoggingCore(object):

    def init(self):
        raise NotImplementedError
        return

    def fini(self):
        raise NotImplementedError
        return

    def isFeatureEnabled(self, feature):
        raise NotImplementedError
        return

    def log(self, feature, group, action, loglevel, **params):
        raise NotImplementedError
        return

    def logImmediately(self, feature, group, action, loglevel, **params):
        raise NotImplementedError
        return

    def ensureSession(self):
        raise NotImplementedError
        return

    def start(self, ensureSession=False):
        raise NotImplementedError
        return

    def send(self):
        raise NotImplementedError
        return


class IUILoggingListener(object):

    def fini(self):
        raise NotImplementedError
        return
