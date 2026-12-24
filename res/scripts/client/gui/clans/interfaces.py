# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/clans/interfaces.py


class IClanListener(object):

    def onClanEnableChanged(self, enabled):
        return

    def onClanInvitesCountReceived(self, clanDbID, invitesCount):
        return

    def onClanAppsCountReceived(self, clanDbID, appsCount):
        return

    def onClanInfoReceived(self, clanDbID, clanInfo):
        return

    def onClanWebVitalInfoChanged(self, clanDbID, fieldName, value):
        return

    def onAccountClanProfileChanged(self, profile):
        return

    def onAccountClanInfoReceived(self, info):
        return

    def onAccountInvitesReceived(self, invites):
        return

    def onAccountAppsReceived(self, applications):
        return

    def onAccountWebVitalInfoChanged(self, fieldName, value):
        return

    def onClanAppStateChanged(self, appId, state):
        return

    def onClanInvitesStateChanged(self, inviteIds, state):
        return

    def onWgncNotificationReceived(self, notifID, item):
        return

    def onMembersListChanged(self, members):
        return
