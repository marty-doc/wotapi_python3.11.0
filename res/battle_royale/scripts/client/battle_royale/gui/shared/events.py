# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/shared/events.py
from __future__ import absolute_import
from gui.shared.events import HasCtxEvent

class DeathZoneEvent(HasCtxEvent):
    UPDATE_DEATH_ZONE = 'deathZone/update'


class AirDropEvent(HasCtxEvent):
    AIR_DROP_SPAWNED = 'onAirDropSpawned'
    AIR_DROP_LANDED = 'onAirDropLanded'
    AIR_DROP_ENTERED = 'onAirDropEntered'
    AIR_DROP_LEFT = 'onAirDropLeft'
    AIR_DROP_NXT_SPAWNED = 'onAirDropNxtSpawned'


class LootEvent(HasCtxEvent):
    LOOT_PICKED_UP = 'onLootPickedUp'
