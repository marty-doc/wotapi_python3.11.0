# Embedded file name: scripts/client/messenger/proto/bw/BWServerSettings.py
from __future__ import absolute_import
from messenger.proto.interfaces import IProtoSettings

class BWServerSettings(IProtoSettings):

    def isEnabled(self):
        return True