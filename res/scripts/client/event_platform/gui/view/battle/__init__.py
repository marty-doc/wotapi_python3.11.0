# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: event_platform/scripts/client/event_platform/gui/view/battle/__init__.py
from __future__ import absolute_import
from frameworks.wulf import WindowLayer
from gui.Scaleform.daapi.settings.views import VIEW_ALIAS
from event_platform.gui.impl.event_battle_page import EventBattlePage
from gui.Scaleform.framework import ViewSettings, ScopeTemplates
__all__ = ('EventBattlePage', )

def getContextMenuHandlers():
    return ()


def getViewSettings():
    return (
     ViewSettings(VIEW_ALIAS.CLASSIC_BATTLE_PAGE, EventBattlePage, 'battlePage.swf', WindowLayer.VIEW, None, ScopeTemplates.DEFAULT_SCOPE),)


def getBusinessHandlers():
    return ()
