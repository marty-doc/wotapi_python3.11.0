# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/Scaleform/daapi/view/lobby/__init__.py
from __future__ import absolute_import
from frameworks.wulf import WindowLayer
from gui.Scaleform.framework import ScopeTemplates, ViewSettings
from gui.Scaleform.framework.package_layout import PackageBusinessHandler
from gui.app_loader import settings as app_settings
from gui.shared.event_bus import EVENT_BUS_SCOPE
from holiday_ops.gui.ho_constants import VIEW_ALIAS

def getViewSettings():
    from holiday_ops.gui.impl.lobby.main_view import MainViewWindow
    return (
     ViewSettings(VIEW_ALIAS.HOLIDAY_OPS, MainViewWindow, 'hangar.swf', WindowLayer.SUB_VIEW, VIEW_ALIAS.HOLIDAY_OPS, ScopeTemplates.LOBBY_SUB_SCOPE),)


def getBusinessHandlers():
    return (
     _HOPackageBusinessHandler(),)


class _HOPackageBusinessHandler(PackageBusinessHandler):

    def __init__(self):
        listeners = (
         (
          VIEW_ALIAS.HOLIDAY_OPS, self.loadViewByCtxEvent),)
        super(_HOPackageBusinessHandler, self).__init__(listeners, app_settings.APP_NAME_SPACE.SF_LOBBY, EVENT_BUS_SCOPE.LOBBY)
        return


def getContextMenuHandlers():
    return ()
