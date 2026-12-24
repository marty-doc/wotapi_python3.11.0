# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/collection/__init__.py
from frameworks.wulf import WindowLayer
from gui.Scaleform.daapi.settings.views import VIEW_ALIAS
from gui.Scaleform.framework import ViewSettings, ScopeTemplates
from gui.Scaleform.framework.package_layout import PackageBusinessHandler
from gui.app_loader import settings as app_settings
from gui.shared import EVENT_BUS_SCOPE

def getStateMachineRegistrators():
    from gui.impl.lobby.collection.states import registerStates, registerTransitions
    return (
     registerStates, registerTransitions)


def getViewSettings():
    from gui.impl.lobby.collection.collection import CollectionWindow
    return (
     ViewSettings(VIEW_ALIAS.COLLECTIONS_PAGE, CollectionWindow, '', WindowLayer.SUB_VIEW, VIEW_ALIAS.COLLECTIONS_PAGE, ScopeTemplates.LOBBY_SUB_SCOPE),)


def getBusinessHandlers():
    return (
     CollectionsPackageBusinessHandler(),)


def getContextMenuHandlers():
    return ()


class CollectionsPackageBusinessHandler(PackageBusinessHandler):

    def __init__(self):
        listeners = (
         (
          VIEW_ALIAS.COLLECTIONS_PAGE, self.loadViewByCtxEvent),)
        super(CollectionsPackageBusinessHandler, self).__init__(listeners, app_settings.APP_NAME_SPACE.SF_LOBBY, EVENT_BUS_SCOPE.LOBBY)
        return
