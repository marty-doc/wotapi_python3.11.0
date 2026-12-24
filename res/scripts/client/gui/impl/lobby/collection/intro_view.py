# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/collection/intro_view.py
from frameworks.wulf import ViewFlags, ViewSettings
from gui.impl.gen.view_models.views.lobby.collection.intro_view_model import IntroViewModel
from gui.impl.pub import ViewImpl
from gui.collection.account_settings import setIntroShown
from gui.shared import g_eventBus, events, EVENT_BUS_SCOPE
from helpers import isPlayerAccount

class IntroView(ViewImpl):
    __slots__ = ()

    def __init__(self, layoutID):
        settings = ViewSettings(layoutID)
        settings.flags = ViewFlags.LOBBY_TOP_SUB_VIEW
        settings.model = IntroViewModel()
        super(IntroView, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(IntroView, self).getViewModel()

    def _finalize(self):
        setIntroShown()
        if isPlayerAccount():
            g_eventBus.handleEvent(events.CollectionsEvent(events.CollectionsEvent.COLLECTION_INTRO_CLOSED), scope=EVENT_BUS_SCOPE.LOBBY)
        super(IntroView, self)._finalize()
        return

    def _getEvents(self):
        return (
         (
          self.viewModel.onClose, self.__onClose),)

    def __onClose(self):
        self.destroyWindow()
        return
