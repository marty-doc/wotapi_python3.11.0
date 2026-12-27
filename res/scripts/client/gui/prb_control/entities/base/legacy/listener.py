# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/prb_control/entities/base/legacy/listener.py
from gui.prb_control.entities.base.listener import IPrbListener

class ILegacyIntroListener(IPrbListener):

    def onLegacyListReceived(self, prebattles):
        return

    def onLegacyRosterReceived(self, prebattleID, iterator):
        return


class ILegacyListener(ILegacyIntroListener):

    def onSettingUpdated(self, entity, settingName, settingValue):
        return

    def onPropertyUpdated(self, entity, propertyName, propertyValue):
        return

    def onTeamStatesReceived(self, entity, team1State, team2State):
        return

    def onPlayerAdded(self, entity, playerInfo):
        return

    def onPlayerRemoved(self, entity, playerInfo):
        return

    def onRostersChanged(self, entity, rosters, full):
        return

    def onPlayerTeamNumberChanged(self, entity, team):
        return

    def onPlayerRosterChanged(self, entity, actorInfo, playerInfo):
        return

    def onPlayerStateChanged(self, entity, roster, accountInfo):
        return
