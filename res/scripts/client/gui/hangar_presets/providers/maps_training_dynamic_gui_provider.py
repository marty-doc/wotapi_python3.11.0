# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/hangar_presets/providers/maps_training_dynamic_gui_provider.py
from constants import QUEUE_TYPE, ARENA_BONUS_TYPE
from gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers import MapsTrainingLobbyHeaderHelper
from gui.hangar_presets.providers import DefaultHangarDynamicGuiProvider

class MapsTrainingHangarDynamicGuiProvider(DefaultHangarDynamicGuiProvider):
    _QUEUE_TYPE = QUEUE_TYPE.MAPS_TRAINING
    _BONUS_TYPES = (ARENA_BONUS_TYPE.MAPS_TRAINING,)
    _LOBBY_HEADER_HELPER = MapsTrainingLobbyHeaderHelper
