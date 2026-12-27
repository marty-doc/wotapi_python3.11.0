# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/grinch_progression_helpers.py
from __future__ import absolute_import
import logging
from gui import GUI_SETTINGS
from gui.Scaleform.daapi.settings.views import VIEW_ALIAS
from gui.shared.event_dispatcher import showBrowserOverlayView
_logger = logging.getLogger(__name__)

def showInfoVideo():
    url = GUI_SETTINGS.grinchProgressionInfo.get('baseURL')
    if url is None:
        _logger.error('grinchProgressionInfo.baseURL is missed')
    showBrowserOverlayView(url, alias=VIEW_ALIAS.WEB_VIEW_TRANSPARENT)
    return
