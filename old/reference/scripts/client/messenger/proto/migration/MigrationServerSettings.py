# Embedded file name: scripts/client/messenger/proto/migration/MigrationServerSettings.py
from __future__ import absolute_import
from messenger.proto.interfaces import IProtoSettings

class MigrationServerSettings(IProtoSettings):

    def isEnabled(self):
        return True