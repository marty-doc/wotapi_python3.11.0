# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/header/__init__.py
from __future__ import absolute_import
from gui.Scaleform.daapi.settings.views import VIEW_ALIAS
from gui.Scaleform.framework import ScopeTemplates, ComponentSettings

def getContextMenuHandlers():
    return ()


def getViewSettings():
    from gui.Scaleform.daapi.view.lobby.LobbyView import LobbyHeaderInject
    from gui.Scaleform.daapi.view.lobby.LobbyView import LobbyFooterInject
    return (
     ComponentSettings(VIEW_ALIAS.LOBBY_HEADER_OVERLAPPING, LobbyHeaderInject, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(VIEW_ALIAS.LOBBY_FOOTER_OVERLAPPING, LobbyFooterInject, ScopeTemplates.DEFAULT_SCOPE))


def getBusinessHandlers():
    return ()
