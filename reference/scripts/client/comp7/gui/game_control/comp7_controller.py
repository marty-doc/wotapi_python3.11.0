# Source Generated with Decompyle++
# File: comp7_controller.pyc (Python 2.7)

from __future__ import absolute_import
import itertools
import logging
import time
from collections import namedtuple
from future.utils import lrange, viewitems, viewvalues
import adisp
import typing
import Event
from Event import EventManager
from PlayerEvents import g_playerEvents
from comp7_core.gui.comp7_core_constants import BATTLE_CTRL_ID
from comp7.gui.comp7_constants import FUNCTIONAL_FLAG
from comp7.gui.entitlements_cache import EntitlementsCache, CacheStatus
from comp7.gui.event_boards.event_boards_items import Comp7LeaderBoard, Comp7PlayerProgression
from comp7.gui.impl.lobby.comp7_helpers.comp7_gui_helpers import isSeasonStatisticsShouldBeShown
from comp7.gui.impl.lobby.comp7_helpers.comp7_shared import getRankById
from comp7.gui.shared import event_dispatcher as comp7_events
from comp7.helpers.comp7_server_settings import Comp7ServerSettings
from comp7_common.comp7_constants import Configs
from comp7_common_const import Comp7QualificationState, SEASON_POINTS_ENTITLEMENTS, qualificationTokenBySeasonNumber, ratingEntNameBySeasonNumber, eliteRankEntNameBySeasonNumber, activityPointsEntNameBySeasonNumber, maxRankEntNameBySeasonNumber
from constants import RESTRICTION_TYPE, COMP7_SCENE, ARENA_BONUS_TYPE, QUEUE_TYPE, ARENA_GUI_TYPE, ROLE_TYPE_TO_LABEL
from disjoint_set import DisjointSet
from gui.ClientUpdateManager import g_clientUpdateManager
from gui.game_control.season_provider import SeasonProvider
from gui.prb_control import prb_getters
from gui.prb_control.entities.base.actions_validator import VehicleActionsValidator
from gui.prb_control.entities.listener import IGlobalListener
from gui.prb_control.items import ValidationResult
from gui.prb_control.settings import PRE_QUEUE_RESTRICTION
from gui.shared import g_eventBus, EVENT_BUS_SCOPE
from gui.shared.events import LobbyHeaderMenuEvent
from gui.shared.gui_items.Vehicle import Vehicle
from gui.shared.utils.requesters import REQ_CRITERIA
from gui.shared.utils.requesters.ItemsRequester import SelectDistinctFilter
from gui.shared.utils.scheduled_notifications import Notifiable, TimerNotifier, SimpleNotifier
from helpers import dependency
from helpers.CallbackDelayer import CallbackDelayer
from helpers.time_utils import ONE_SECOND, getTimeDeltaFromNow, getServerUTCTime
from items import vehicles
from skeletons.gui.battle_session import IBattleSessionProvider
from skeletons.gui.event_boards_controllers import IEventBoardController
from skeletons.gui.game_control import IComp7Controller, IHangarSpaceSwitchController, IHangarLoadingController
from skeletons.gui.shared import IItemsCache
_logger = logging.getLogger(__name__)
if typing.TYPE_CHECKING:
    from typing import Optional, Any
    from comp7.helpers.comp7_server_settings import Comp7Config, Comp7RanksConfig
    from items.artefacts import Equipment
    from items.vehicles import VehicleType

class Comp7Controller(Notifiable, SeasonProvider, IComp7Controller, IGlobalListener):
    __module__ = __name__
# WARNING: Decompyle incomplete


class _LeaderboardDataProvider(object):
    _LeaderboardDataProvider__EVENT_ID = 'comp7'
    _LeaderboardDataProvider__LEADERBOARD_ID = 0
    _LeaderboardDataProvider__FIRST_PAGE_ID = 0
    _LeaderboardDataProvider__MASTER_RANK_ID = 2
    _LeaderboardDataProvider__eventsController = dependency.descriptor(IEventBoardController)
    _LeaderboardDataProvider__comp7Controller = dependency.descriptor(IComp7Controller)
    _OwnData = namedtuple('_OwnData', 'isSuccess, position, points, battlesCount')
    
    def __init__(self):
        self._LeaderboardDataProvider__lastUpdateTimestamp = 0
        self._LeaderboardDataProvider__nextUpdateTimestamp = None
        self._LeaderboardDataProvider__pageSize = 0
        self._LeaderboardDataProvider__recordsCount = 0
        self._LeaderboardDataProvider__eliteRankPositionThreshold = None
        self._LeaderboardDataProvider__eliteRankPointsThreshold = None
        self._LeaderboardDataProvider__cachedPages = { }

    
    def getEliteRankPercent(self):
        return self._LeaderboardDataProvider__getRanksConfig().eliteRankPercent

    
    def getMinimumPointsNeeded(self):
        for d in self._LeaderboardDataProvider__getRanksConfig().divisions:
            if d.rank == self._LeaderboardDataProvider__MASTER_RANK_ID:
                continue
                divisions = [][d]
                return min((lambda .0: continue)(divisions))

    
    def getRecordsCount(self, callback):
        yield self._LeaderboardDataProvider__invalidateMetaData()
        isSuccess = None
        callback((self._LeaderboardDataProvider__recordsCount, isSuccess))

    getRecordsCount = adisp.adisp_async(adisp.adisp_process(getRecordsCount))
    
    def getLastElitePosition(self, callback):
        yield self._LeaderboardDataProvider__invalidateMetaData()
        isSuccess = None
        callback((self._LeaderboardDataProvider__eliteRankPositionThreshold, isSuccess))

    getLastElitePosition = adisp.adisp_async(adisp.adisp_process(getLastElitePosition))
    
    def getLastEliteRating(self, callback):
        yield self._LeaderboardDataProvider__invalidateMetaData()
        isSuccess = None
        callback((self._LeaderboardDataProvider__eliteRankPointsThreshold, isSuccess))

    getLastEliteRating = adisp.adisp_async(adisp.adisp_process(getLastEliteRating))
    
    def getOwnData(self, callback):
        yield self._LeaderboardDataProvider__eventsController.getMyLeaderboardInfo(self._LeaderboardDataProvider__EVENT_ID, self._LeaderboardDataProvider__LEADERBOARD_ID, showNotification = False)
        myInfo = None
        if myInfo is not None:
            position = myInfo.getRank()
            if position is not None:
                yield self._LeaderboardDataProvider__invalidateMetaData()
                if position > self._LeaderboardDataProvider__recordsCount:
                    position = None
                
            callback(self._OwnData(True, position, myInfo.getP2(), myInfo.getBattlesCount()))
        else:
            callback(self._OwnData(False, None, None, None))

    getOwnData = adisp.adisp_async(adisp.adisp_process(getOwnData))
    
    def getLastUpdateTime(self, callback):
        yield self._LeaderboardDataProvider__invalidateMetaData()
        isSuccess = None
        callback((self._LeaderboardDataProvider__lastUpdateTimestamp, isSuccess))

    getLastUpdateTime = adisp.adisp_async(adisp.adisp_process(getLastUpdateTime))
    
    def getTableRecords(self, limit, offset, callback = None):
        if not self._LeaderboardDataProvider__pageSize:
            yield self._LeaderboardDataProvider__loadPageSize()
            if not self._LeaderboardDataProvider__pageSize:
                _logger.error('Something went wrong during requesting comp7 leaderboard page: invalid page size')
                callback(None)
                return None
        (startPage, endPage) = ()
        (startRecord, endRecord) = self._LeaderboardDataProvider__getRanges(limit, offset, self._LeaderboardDataProvider__pageSize)
        pageIDs = lrange(startPage, endPage + 1)
        yield self._LeaderboardDataProvider__requestPages(pageIDs)
        result = None
        if result:
            records = list((itertools.chain.from_iterable,)((lambda .0: continue)(pageIDs)))
            records = records[startRecord:endRecord + 1]
        else:
            records = None
        callback(records)

    getTableRecords = adisp.adisp_async(adisp.adisp_process(getTableRecords))
    
    def flushTableRecords(self):
        self._LeaderboardDataProvider__cachedPages.clear()

    
    def __invalidateMetaData(self, callback):
        result = True
        if self._LeaderboardDataProvider__nextUpdateTimestamp is None or getServerUTCTime() > self._LeaderboardDataProvider__nextUpdateTimestamp:
            yield self._LeaderboardDataProvider__requestPages([
                self._LeaderboardDataProvider__FIRST_PAGE_ID])
            result = None
        callback(result)

    _LeaderboardDataProvider__invalidateMetaData = adisp.adisp_async(adisp.adisp_process(__invalidateMetaData))
    
    def __requestPages(self, pageIDs, callback = None):
        if self._LeaderboardDataProvider__nextUpdateTimestamp and self._LeaderboardDataProvider__nextUpdateTimestamp <= getServerUTCTime():
            self._LeaderboardDataProvider__clearCache()
        if not self._LeaderboardDataProvider__eventsController.hasEvents():
            _logger.warning('Empty events on controller while requesting pages. Reloading.')
            yield self._LeaderboardDataProvider__eventsController.getEvents(onlySettings = True)
            if not self._LeaderboardDataProvider__eventsController.hasEvents():
                _logger.error('Leaderboard pages request failed. Pages ids: %s', pageIDs)
                callback(False)
                return None
        for pageID in self._LeaderboardDataProvider__getPagesToLoad(pageIDs):
            yield self._LeaderboardDataProvider__eventsController.getLeaderboard(self._LeaderboardDataProvider__EVENT_ID, self._LeaderboardDataProvider__LEADERBOARD_ID, pageID + 1, leaderBoardClass = Comp7LeaderBoard, showNotification = False)
            page = None
            if page is None:
                result = False
                break
            updateTimestamp = page.getLastLeaderboardRecalculationTS()
            if updateTimestamp > self._LeaderboardDataProvider__lastUpdateTimestamp:
                self._LeaderboardDataProvider__clearCache()
                self._LeaderboardDataProvider__lastUpdateTimestamp = updateTimestamp
                self._LeaderboardDataProvider__nextUpdateTimestamp = page.getNextLeaderboardRecalculationTS()
                self._LeaderboardDataProvider__eliteRankPositionThreshold = page.getLastEliteUserPosition()
                self._LeaderboardDataProvider__eliteRankPointsThreshold = page.getLastEliteUserRating()
                self._LeaderboardDataProvider__recordsCount = page.getRecordsCount()
            self._LeaderboardDataProvider__cachedPages[pageID] = page.getExcelItems()
        else:
            result = True
        callback(result)

    _LeaderboardDataProvider__requestPages = adisp.adisp_async(adisp.adisp_process(__requestPages))
    
    def _LeaderboardDataProvider__getPagesToLoad(self, pageIDs):
        reqiredSet = set(pageIDs)
        while not reqiredSet.issubset(set(self._LeaderboardDataProvider__cachedPages.keys())):
            yield (reqiredSet - set(self._LeaderboardDataProvider__cachedPages.keys())).pop()

    
    def __loadPageSize(self, callback):
        if not self._LeaderboardDataProvider__eventsController.hasEvents():
            yield self._LeaderboardDataProvider__eventsController.getEvents(onlySettings = True)
        eventSettings = self._LeaderboardDataProvider__eventsController.getEventsSettingsData()
        if eventSettings and eventSettings.getEvent(self._LeaderboardDataProvider__EVENT_ID):
            self._LeaderboardDataProvider__pageSize = eventSettings.getEvent(self._LeaderboardDataProvider__EVENT_ID).getPageSize()
        else:
            self._LeaderboardDataProvider__pageSize = 0
        callback(None)

    _LeaderboardDataProvider__loadPageSize = adisp.adisp_async(adisp.adisp_process(__loadPageSize))
    
    def _LeaderboardDataProvider__clearCache(self):
        self._LeaderboardDataProvider__lastUpdateTimestamp = 0
        self._LeaderboardDataProvider__eliteRankPositionThreshold = None
        self._LeaderboardDataProvider__eliteRankPointsThreshold = None
        self._LeaderboardDataProvider__masterRankPositionThreshold = None
        self._LeaderboardDataProvider__cachedPages.clear()

    
    def _LeaderboardDataProvider__getRanksConfig(self):
        return self._LeaderboardDataProvider__comp7Controller.getRanksConfig()

    
    def __getRanges(limit, offset, pageSize):
        (startPage, startRecord) = divmod(offset, pageSize)
        endPage = (offset + limit - 1) // pageSize
        endRecord = startRecord + limit - 1
        return ((startPage, endPage), (startRecord, endRecord))

    _LeaderboardDataProvider__getRanges = staticmethod(__getRanges)


class _ProgressionDataProvider(object):
    _ProgressionDataProvider__eventsController = dependency.descriptor(IEventBoardController)
    _ProgressionDataProvider__comp7Controller = dependency.descriptor(IComp7Controller)
    _ProgressionDataProvider__EVENT_ID = 'comp7'
    _ProgressionDataProvider__LEADERBOARD_ID = 0
    
    def __init__(self):
        self._ProgressionDataProvider__playerProgression = None
        self.onDataFetched = Event.Event()
        self._ProgressionDataProvider__lastUpdatedTimestamp = 0

    
    def playerProgression(self):
        return self._ProgressionDataProvider__playerProgression

    playerProgression = property(playerProgression)
    
    def lastUpdatedTimestamp(self):
        return self._ProgressionDataProvider__lastUpdatedTimestamp

    lastUpdatedTimestamp = property(lastUpdatedTimestamp)
    
    def requestUpdate(self):
        self._fetchProgression()

    
    def _fetchProgression(self):
        yield self._ProgressionDataProvider__eventsController.getPlayerProgression(self._ProgressionDataProvider__EVENT_ID, self._ProgressionDataProvider__LEADERBOARD_ID, progressionClass = Comp7PlayerProgression, showNotification = False)
        self._ProgressionDataProvider__playerProgression = None
        self._ProgressionDataProvider__lastUpdatedTimestamp = time.time()
        self.onDataFetched()

    _fetchProgression = adisp.adisp_process(_fetchProgression)


