# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/mapbox/mapbox_info_overlay.py
from gui.Scaleform.daapi.view.lobby.shared.web_view import WebView
from gui.impl.lobby.mapbox.sound import getMapboxViewSoundSpace

class MapBoxInfoOverlay(WebView):
    _COMMON_SOUND_SPACE = getMapboxViewSoundSpace()
