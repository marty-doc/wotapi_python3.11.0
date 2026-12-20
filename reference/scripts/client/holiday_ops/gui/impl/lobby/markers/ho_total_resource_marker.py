# Source Generated with Decompyle++
# File: ho_total_resource_marker.pyc (Python 2.7)

from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from helpers import dependency, time_utils
from holiday_ops.gui.ho_constants import RESOURCES_ORDER, HOObjects
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.markers.ho_total_resource_marker_model import HoTotalResourceMarkerModel, MarkerType
from holiday_ops.gui.impl.lobby.markers.ho_hangar_marker_view import HOHangarMarkerView
from holiday_ops.helpers.ho_resource_collecting_helper import getAvgResourcesByCollecting, isCollectingAvailable, getCollectingCooldownTime
from holiday_ops.helpers.holiday_ops_helper import getHOGeneralConfig
from holiday_ops.helpers.navigation import HolidayOpsNavigation
from holiday_ops.skeletons.game_control import IFriendServiceController, IHolidayOpsController
from skeletons.gui.shared import IItemsCache

class HOTotalResourceMarkerView(HOHangarMarkerView):
    _HOTotalResourceMarkerView__friendService = dependency.descriptor(IFriendServiceController)
    _HOTotalResourceMarkerView__hoController = dependency.descriptor(IHolidayOpsController)
    _HOTotalResourceMarkerView__itemsCache = dependency.descriptor(IItemsCache)
    
    def __init__(self, *args, **kwargs):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops_marker.ho_total_resource_marker())
        settings.model = HoTotalResourceMarkerModel()
        settings.args = args
        settings.kwargs = kwargs
        super(HOTotalResourceMarkerView, self).__init__(settings)

    
    def viewModel(self):
        return super(HOTotalResourceMarkerView, self).getViewModel()

    viewModel = property(viewModel)
    
    def _onLoading(self, *args, **kwargs):
        super(HOTotalResourceMarkerView, self)._onLoading(*args, **args)
        self._HOTotalResourceMarkerView__updateMarker()

    
    def _getEvents(self):
        events = super(HOTotalResourceMarkerView, self)._getEvents()
        return events + ((self._objectObserver.onObjectStateChanged, self._HOTotalResourceMarkerView__onObjectStateChanged), (self._HOTotalResourceMarkerView__hoController.resourceCollecting.onSwitchCollectingState, self._HOTotalResourceMarkerView__onSwitchCollectingState), (self._HOTotalResourceMarkerView__friendService.onSwitchFriendCollectingState, self._HOTotalResourceMarkerView__onSwitchCollectingState), (self._HOTotalResourceMarkerView__friendService.onFriendHangarEnter, self._HOTotalResourceMarkerView__onFriendHangar), (self._HOTotalResourceMarkerView__friendService.onFriendHangarExit, self._HOTotalResourceMarkerView__onFriendHangar), (self._HOTotalResourceMarkerView__friendService.onBestFriendsUpdated, self._HOTotalResourceMarkerView__onFriendHangar), (self._HOTotalResourceMarkerView__itemsCache.onSyncCompleted, self._HOTotalResourceMarkerView__onSyncCompleted))

    
    def _HOTotalResourceMarkerView__onObjectStateChanged(self, _):
        self._HOTotalResourceMarkerView__updateMarker()

    
    def _HOTotalResourceMarkerView__updateMarker(self):
        with self.viewModel.transaction() as model:
            model.setAmount(getAvgResourcesByCollecting() * len(RESOURCES_ORDER))
            if self._HOTotalResourceMarkerView__friendService.isInFriendHangar:
                pass
            1(MarkerType.DEFAULT)
            model.setIsDisabled(not isCollectingAvailable())

    
    def _canShowMarkers(self):
        cooldownTime = getCollectingCooldownTime()
        eventEndTimeTill = getHOGeneralConfig().getEventEndTime() - time_utils.getServerUTCTime()
        isInFriendHangar = self._HOTotalResourceMarkerView__friendService.isInFriendHangar
        isBestFriend = self._HOTotalResourceMarkerView__friendService.friendHangarSpaId in self._HOTotalResourceMarkerView__friendService.bestFriendList
        friendCooldown = self._HOTotalResourceMarkerView__friendService.getFriendCollectingCooldownTime()
        if super(HOTotalResourceMarkerView, self)._canShowMarkers():
            if isInFriendHangar or isBestFriend:
                return friendCooldown < eventEndTimeTill
        return isBestFriend < eventEndTimeTill

    
    def _setMarkerVisible(self, isVisible):
        with self.viewModel.transaction() as model:
            if isVisible:
                pass
            model.setIsVisible(HolidayOpsNavigation.getCurrentObject() != HOObjects.RESOURCES)

    
    def _HOTotalResourceMarkerView__onSwitchCollectingState(self, _):
        self._HOTotalResourceMarkerView__updateMarker()

    
    def _HOTotalResourceMarkerView__onFriendHangar(self, *_):
        self._HOTotalResourceMarkerView__updateMarker()

    
    def _HOTotalResourceMarkerView__onSyncCompleted(self, *_):
        self._HOTotalResourceMarkerView__updateMarker()



