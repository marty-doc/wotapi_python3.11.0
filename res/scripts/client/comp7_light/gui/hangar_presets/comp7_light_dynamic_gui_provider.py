# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_light/scripts/client/comp7_light/gui/hangar_presets/comp7_light_dynamic_gui_provider.py
from __future__ import absolute_import
from comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers import Comp7LightLobbyHeaderHelper
from comp7_light.gui.impl.lobby.missions.missions_helpers import Comp7LightMissionsGuiHelper
from constants import QUEUE_TYPE, ARENA_BONUS_TYPE
from gui.hangar_presets.providers.default_dynamic_gui_provider import DefaultHangarDynamicGuiProvider

class Comp7LightHangarDynamicGuiProvider(DefaultHangarDynamicGuiProvider):
    _QUEUE_TYPE = QUEUE_TYPE.COMP7_LIGHT
    _BONUS_TYPES = (ARENA_BONUS_TYPE.COMP7_LIGHT,)
    _LOBBY_HEADER_HELPER = Comp7LightLobbyHeaderHelper
    _MISSIONS_HELPER = Comp7LightMissionsGuiHelper
