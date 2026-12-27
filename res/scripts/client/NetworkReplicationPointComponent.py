# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/NetworkReplicationPointComponent.py
from __future__ import absolute_import
import logging, CGF
from BigWorld import DynamicScriptComponent
from cgf_network import ClientReplicableDataSingleton, ReplicationState, ObjectCommand
_logger = logging.getLogger(__name__)

class NetworkReplicationPointComponent(DynamicScriptComponent):

    def __init__(self):
        super(NetworkReplicationPointComponent, self).__init__()
        self.storage = CGF.findSingleton(self.entity.spaceID, ClientReplicableDataSingleton)
        if self.storage is None:
            _logger.error('Failed to find a ClientReplicableDataSingleton')
            return
        else:
            self.__processCreation()
            self.__processRemoved()
            return

    def onLeaveWorld(self):
        self.onDestroy()
        return

    def onDestroy(self):
        for status in self.status:
            self.__createRemoveState(status['networkID'])

        return

    def setSlice_removed(self, changePath, _):
        if self.removed is None:
            return
        else:
            begin, end = changePath[0]
            for nid in self.removed[begin:end]:
                self.__createRemoveState(nid)

            return

    def setSlice_status(self, changePath, _):
        if self.status is None:
            return
        else:
            begin, end = changePath[0]
            if begin == end:
                return
            for status in self.status[begin:end]:
                self.__createAddState(status)

            return

    def setNested_status(self, changePath, _):
        if self.status is None:
            return
        else:
            self.__createUpdateState(self.status[changePath[0]])
            return

    def __processCreation(self):
        for status in self.status:
            self.__createAddState(status)

        return

    def __processRemoved(self):
        for nid in self.removed:
            self.__createRemoveState(nid)

        return

    def __createAddState(self, status):
        self.storage.add(ReplicationState(status['prefabPath'], ObjectCommand.Add, status['recreateMethod'], status['networkID'], status['parentID'], status['active']))
        return

    def __createRemoveState(self, nid):
        self.storage.remove(nid)
        return

    def __createUpdateState(self, status):
        self.storage.update(status['networkID'], status['active'])
        return
