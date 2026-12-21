# Source Generated with Decompyle++
# File: ho_resource_marker_view.pyc (Python 2.7)

from __future__ import absolute_import
from wg_async import delay, wg_async, wg_await
from frameworks.wulf import ViewSettings
from skeletons.gui.lobby_context import ILobbyContext
from skeletons.gui.shared import IItemsCache
from gui.impl.gen import R
from gui.shared import EVENT_BUS_SCOPE, g_eventBus
from helpers import dependency, time_utils
from helpers.server_settings import serverSettingsChangeListener
from holiday_ops.gui.ho_constants import HOObjects, SyncDataKeys
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.ho_constants import Resource
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.markers.ho_resource_marker_model import AnimationState, HoResourceMarkerModel, MarkerType
from holiday_ops.gui.impl.lobby.markers.ho_hangar_marker_view import HOHangarMarkerView
from holiday_ops.gui.shared.events import ResourcesEvent
from holiday_ops.helpers.ho_resource_collecting_helper import getAvgResourcesByCollecting, getCollectingCooldownTime, isCollectingAvailable
from holiday_ops.helpers.holiday_ops_helper import getHOGeneralConfig
from holiday_ops.helpers.navigation import HolidayOpsNavigation
from holiday_ops.skeletons.game_control import IFriendServiceController
from holiday_ops_common.settings import CONFIG_NAME, ResourceCollectingConsts

class HOResourceMarkerView(HOHangarMarkerView):
    RESOURCE_NAME = ''
    _HOResourceMarkerView__lobbyContext = dependency.descriptor(ILobbyContext)
    _HOResourceMarkerView__friendService = dependency.descriptor(IFriendServiceController)
    _HOResourceMarkerView__itemsCache = dependency.descriptor(IItemsCache)
    
    def __init__(self, *args, **kwargs):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops_marker.ho_resource_marker(), model = HoResourceMarkerModel(), args = args, kwargs = kwargs)
        self._HOResourceMarkerView__lockForCustomAnimation = False
        super(HOResourceMarkerView, self).__init__(settings)

    
    def viewModel(self):
        return self.getViewModel()

    viewModel = property(viewModel)
    
    def _onLoading(self, *args, **kwargs):
        super(HOResourceMarkerView, self)._onLoading(*args, **args)
        self.viewModel.setResourceType(self.RESOURCE_NAME.value)
        self._HOResourceMarkerView__initAnimState()
        self._HOResourceMarkerView__updateData()

    
    def _setMarkerVisible(self, isVisible):
        with self.viewModel.transaction() as model:
            if isVisible:
                pass
            model.setIsVisible(HolidayOpsNavigation.getCurrentObject() == HOObjects.RESOURCES)

    
    def _canShowMarkers(self):
        cooldownTime = getCollectingCooldownTime()
        eventEndTimeTill = getHOGeneralConfig().getEventEndTime() - time_utils.getServerUTCTime()
        isInFriendHangar = self._HOResourceMarkerView__friendService.isInFriendHangar
        isBestFriend = self._HOResourceMarkerView__friendService.friendHangarSpaId in self._HOResourceMarkerView__friendService.bestFriendList
        friendCooldown = self._HOResourceMarkerView__friendService.getFriendCollectingCooldownTime()
        if super(HOResourceMarkerView, self)._canShowMarkers():
            if isInFriendHangar or isBestFriend:
                return friendCooldown < eventEndTimeTill
        return isBestFriend < eventEndTimeTill

    
    def _getEvents(self):
        resHelper = self._hoController.resourceCollecting
        return super(HOResourceMarkerView, self)._getEvents() + ((self.viewModel.onAnimationEnd, self._HOResourceMarkerView__onCollectingAnimationEnd), (self.viewModel.onAnimationStart, self._HOResourceMarkerView__onCollectingAnimationStart), (self._hoController.onDataUpdated, self._HOResourceMarkerView__onDataUpdated), (self._HOResourceMarkerView__friendService.onFriendHangarEnter, self._HOResourceMarkerView__onFriendHangarEnter), (self._HOResourceMarkerView__friendService.onFriendHangarExit, self._HOResourceMarkerView__onFriendHangarExit), (self._HOResourceMarkerView__friendService.onBestFriendsUpdated, self._HOResourceMarkerView__onBestFriendsUpdated), (resHelper.onStartCollectingAnim, self._HOResourceMarkerView__onCollectingAnimStart), (resHelper.onStartCollectingAvailableAnim, self._HOResourceMarkerView__onStartCollectingAvailableAnim), (resHelper.onCancelCollectingAnim, self._HOResourceMarkerView__onCancelCollectingAnim), (resHelper.onCollectingUpdateLock, self._HOResourceMarkerView__onCollectingUpdateLock), (self._HOResourceMarkerView__lobbyContext.getServerSettings().onServerSettingsChange, self._HOResourceMarkerView__onServerSettingsChanged), (self._HOResourceMarkerView__itemsCache.onSyncCompleted, self._HOResourceMarkerView__onSyncCompleted))

    
    def _HOResourceMarkerView__initAnimState(self):
        if isCollectingAvailable():
            pass
        1(AnimationState.DISABLED)

    
    def __onCollectingAnimStart(self, resourceName, waitAnim):
        if resourceName != self.RESOURCE_NAME:
            return None
        None.viewModel.setAnimationState(AnimationState.COLLECTING)
        if not waitAnim:
            yield wg_await(delay(0.1))
            if self.viewModel:
                self._HOResourceMarkerView__initAnimState()
            

    _HOResourceMarkerView__onCollectingAnimStart = wg_async(__onCollectingAnimStart)
    
    def _HOResourceMarkerView__onStartCollectingAvailableAnim(self):
        self.viewModel.setAnimationState(AnimationState.AVAILABLE)

    
    def _HOResourceMarkerView__onCancelCollectingAnim(self):
        if self.viewModel.getAnimationState() == AnimationState.COLLECTING:
            self._HOResourceMarkerView__initAnimState()

    
    def _HOResourceMarkerView__onCollectingAnimationEnd(self):
        self.viewModel.setAnimationState(AnimationState.DISABLED)
        self._HOResourceMarkerView__updateVisibility()

    
    def _HOResourceMarkerView__onCollectingAnimationStart(self):
        g_eventBus.handleEvent(ResourcesEvent(eventType = ResourcesEvent.RESOURCE_COLLECTED, ctx = {
            'resource': self.RESOURCE_NAME }), scope = EVENT_BUS_SCOPE.LOBBY)

    
    def _HOResourceMarkerView__onFriendHangarEnter(self, *_):
        self._HOResourceMarkerView__lockForCustomAnimation = False
        self._HOResourceMarkerView__updateData()
        self._HOResourceMarkerView__initAnimState()

    
    def _HOResourceMarkerView__onFriendHangarExit(self, *_):
        self._HOResourceMarkerView__lockForCustomAnimation = False
        self._HOResourceMarkerView__updateData()
        self._HOResourceMarkerView__initAnimState()

    
    def _HOResourceMarkerView__onDataUpdated(self, keys, _):
        if SyncDataKeys.RESOURCE_COLLECTING in keys and self._HOResourceMarkerView__lockForCustomAnimation is False:
            self._HOResourceMarkerView__updateData()

    
    def _HOResourceMarkerView__onSyncCompleted(self, *_):
        if self._HOResourceMarkerView__lockForCustomAnimation is False:
            self._HOResourceMarkerView__updateData()

    
    def _HOResourceMarkerView__onBestFriendsUpdated(self):
        if not self._HOResourceMarkerView__lockForCustomAnimation:
            self._HOResourceMarkerView__updateVisibility()
            self._HOResourceMarkerView__initAnimState()

    
    def _HOResourceMarkerView__onCollectingUpdateLock(self, enable):
        self._HOResourceMarkerView__lockForCustomAnimation = enable
        if enable is False:
            self._HOResourceMarkerView__updateData()

    
    def _HOResourceMarkerView__updateData(self):
        self._HOResourceMarkerView__updateVisibility()
        with self.viewModel.transaction() as model:
            if not self._HOResourceMarkerView__friendService.isInFriendHangar:
                self.viewModel.setMarkerType(MarkerType.DEFAULT)
            else:
                self.viewModel.setMarkerType(MarkerType.FRIEND)
            model.setCollectAmount(getAvgResourcesByCollecting())

    
    def _HOResourceMarkerView__updateVisibility(self):
        self._setMarkerVisible(self._canShowMarkers())

    
    def __onServerSettingsChanged(self, diff):
        if diff.get(CONFIG_NAME).get(ResourceCollectingConsts.CONFIG_NAME):
            self._HOResourceMarkerView__updateData()

    _HOResourceMarkerView__onServerSettingsChanged = serverSettingsChangeListener(CONFIG_NAME)(__onServerSettingsChanged)


class HOCrystalMarkerView(HOResourceMarkerView):
    RESOURCE_NAME = Resource.CRYSTAL


class HOEmeraldMarkerView(HOResourceMarkerView):
    RESOURCE_NAME = Resource.EMERALD


class HOAmberMarkerView(HOResourceMarkerView):
    RESOURCE_NAME = Resource.AMBER


class HOIronMarkerView(HOResourceMarkerView):
    RESOURCE_NAME = Resource.IRON


