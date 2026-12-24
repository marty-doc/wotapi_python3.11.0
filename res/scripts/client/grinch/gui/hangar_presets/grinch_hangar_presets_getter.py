# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/hangar_presets/grinch_hangar_presets_getter.py
from __future__ import absolute_import
from grinch_common.grinch_constants import QUEUE_TYPE, ARENA_BONUS_TYPE
from grinch.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers import GrinchLobbyHeaderHelper
from gui.hangar_presets.providers.default_dynamic_gui_provider import DefaultHangarDynamicGuiProvider

class GrinchPresetsGetter(DefaultHangarDynamicGuiProvider):
    __slots__ = ()
    _QUEUE_TYPE = QUEUE_TYPE.GRINCH
    _BONUS_TYPES = (ARENA_BONUS_TYPE.GRINCH,)
    _LOBBY_HEADER_HELPER = GrinchLobbyHeaderHelper
