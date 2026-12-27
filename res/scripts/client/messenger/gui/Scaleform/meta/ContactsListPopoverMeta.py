# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/messenger/gui/Scaleform/meta/ContactsListPopoverMeta.py
from gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView import SmartPopOverView

class ContactsListPopoverMeta(SmartPopOverView):

    def addToFriends(self, uid, name):
        self._printOverrideError('addToFriends')
        return

    def addToIgnored(self, uid, name):
        self._printOverrideError('addToIgnored')
        return

    def isEnabledInRoaming(self, uid):
        self._printOverrideError('isEnabledInRoaming')
        return

    def changeGroup(self, dbId, contactName, groupData):
        self._printOverrideError('changeGroup')
        return

    def copyIntoGroup(self, contactDbId, groupData):
        self._printOverrideError('copyIntoGroup')
        return

    def as_setInitInfoS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setInitInfo(data)
        return

    def as_editGroupS(self, targetGroupName):
        if self._isDAAPIInited():
            return self.flashObject.as_editGroup(targetGroupName)
        return

    def as_removeGroupS(self, targetGroupName):
        if self._isDAAPIInited():
            return self.flashObject.as_removeGroup(targetGroupName)
        return

    def as_createContactNoteS(self, userName, databaseID):
        if self._isDAAPIInited():
            return self.flashObject.as_createContactNote(userName, databaseID)
        return

    def as_editContactNoteS(self, userName, databaseID):
        if self._isDAAPIInited():
            return self.flashObject.as_editContactNote(userName, databaseID)
        return
