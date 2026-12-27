# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/event/stats.py
from __future__ import absolute_import
from PlayerEvents import g_playerEvents
from constants import ARENA_PERIOD
from gui.Scaleform.daapi.view.meta.EventStatsMeta import EventStatsMeta
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
from gui.battle_control.arena_info.interfaces import IArenaVehiclesController
from gui.shared.badges import buildBadge
from gui.Scaleform.settings import ICONS_SIZES

class EventStats(EventStatsMeta, IArenaVehiclesController):
    sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self):
        super(EventStats, self).__init__()
        self._title = None
        self._desc = None
        self._points = {}
        self.__arenaDP = self.sessionProvider.getArenaDP()
        return

    def invalidateArenaInfo(self):
        self.__updateTitleAndDescription()
        self.__updateStats()
        return

    def invalidateVehiclesStats(self, arenaDP):
        self.__updateStats()
        return

    def addVehicleInfo(self, vo, arenaDP):
        if not arenaDP.isAllyTeam(vo.team):
            return
        self.__updateStats()
        return

    def updateVehiclesInfo(self, updated, arenaDP):
        self.__updateStats()
        return

    def updateVehiclesStats(self, updated, arenaDP):
        self.__updateStats()
        return

    def _populate(self):
        super(EventStats, self)._populate()
        self.sessionProvider.addArenaCtrl(self)
        g_playerEvents.onArenaPeriodChange += self.__onArenaPeriodChange
        self.__updateTitleAndDescription()
        self.__updateStats()
        return

    def _dispose(self):
        g_playerEvents.onArenaPeriodChange -= self.__onArenaPeriodChange
        self.sessionProvider.removeArenaCtrl(self)
        super(EventStats, self)._dispose()
        return

    def __updateTitleAndDescription(self):
        if self._title and self._desc:
            self.as_updateTitleS(self._title, self._desc)
        return

    def __updateStats(self):
        infoIterator = self.__arenaDP.getVehiclesInfoIterator()
        self.as_updatePlayerStatsS([self.__makePlayerInfo(vInfo) for vInfo in infoIterator if self.__arenaDP.isAllyTeam(vInfo.team)])
        return

    def __makePlayerInfo(self, vInfo):
        playerVehicle = self.__arenaDP.getVehicleInfo()
        playerSquad = playerVehicle.squadIndex
        vehID = vInfo.vehicleID
        badgeID = vInfo.selectedBadge
        suffixBadgeId = vInfo.selectedSuffixBadge
        vStats = self.__arenaDP.getVehicleStats(vehID)
        frags = vStats.frags if vStats is not None else 0
        isSquad = playerSquad > 0 and playerSquad == vInfo.squadIndex
        isPlayerHimself = vehID == playerVehicle.vehicleID
        playerName = vInfo.player.name
        if vInfo.player.clanAbbrev:
            playerName = ('{}[{}]').format(vInfo.player.name, vInfo.player.clanAbbrev)
        badge = buildBadge(badgeID, vInfo.getBadgeExtraInfo())
        badgeVO = badge.getBadgeVO(ICONS_SIZES.X24, {'isAtlasSource': True}, shortIconName=True) if badge else None
        return {'playerName': playerName, 
           'squadIndex': (str(vInfo.squadIndex) if vInfo.squadIndex else ''), 
           'badgeVO': badgeVO, 
           'suffixBadgeIcon': (('badge_{}').format(suffixBadgeId) if suffixBadgeId else ''), 
           'suffixBadgeStripIcon': (('strip_{}').format(suffixBadgeId) if suffixBadgeId else ''), 
           'isAlive': (vInfo.isAlive()), 
           'isSquad': isSquad, 
           'points': (str(int(self.getPoints(vehID)))), 
           'kills': (str(int(frags))), 
           'vehicleName': (vInfo.vehicleType.shortName), 
           'vehicleTypeIcon': (('fullStatsVehicleType_green_{}').format(vInfo.vehicleType.classTag)), 
           'isPlayerHimself': isPlayerHimself}

    def getPoints(self, vehID):
        return self._points.get(vehID, 0)

    def setPoints(self, vehID, points):
        self._points[vehID] = points
        return

    def setTitle(self, title):
        self._title = title
        return

    def setDescription(self, desc):
        self._desc = desc
        return

    def __onArenaPeriodChange(self, period, periodEndTime, periodLength, periodAdditionalInfo):
        if period == ARENA_PERIOD.BATTLE:
            self.__updateStats()
        return
