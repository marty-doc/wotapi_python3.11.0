# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/info_page_presenter.py
from __future__ import absolute_import
from frameworks.wulf import ViewModel
from gui.impl.pub.view_component import ViewComponent
from helpers import dependency
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.ho_constants import PluginPath
from holiday_ops.skeletons.game_control import IHolidayOpsController
from skeletons.gui.lobby_context import ILobbyContext
from skeletons.gui.server_events import IEventsCache

class InfoPagePresenter(ViewComponent[ViewModel]):
    __eventsCache = dependency.descriptor(IEventsCache)
    __hoController = dependency.descriptor(IHolidayOpsController)
    __lobbyContext = dependency.descriptor(ILobbyContext)

    def __init__(self):
        self.__hasNYResourcesReward = False
        super(InfoPagePresenter, self).__init__(model=ViewModel)
        return

    def _onLoading(self, *args, **kwargs):
        super(InfoPagePresenter, self)._onLoading(*args, **kwargs)
        self.__update()
        return

    def _getEvents(self):
        return (
         (
          self.__hoController.onStateChanged, self.__update),)

    def __update(self):
        parentView = self.getParentView()
        if parentView and self.__hoController.isEnabled():
            parentView.viewModel.setStandardBlockPlugin(PluginPath.INFOPAGE.value)
        return
