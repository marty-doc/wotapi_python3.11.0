# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/FLVehicleRegenerationKitComponent.py
from __future__ import absolute_import
import BigWorld
from PlayerEvents import g_playerEvents
from gui.battle_control.battle_constants import VEHICLE_VIEW_STATE
from frontline import invalidateVehicleMarkerState, isAvatarReady
from vehicle_systems.stricted_loading import makeCallbackWeak

class FLVehicleRegenerationKitComponent(BigWorld.DynamicScriptComponent):
    _CALLBACK_DELAY = 0.5

    def __init__(self):
        super(FLVehicleRegenerationKitComponent, self).__init__()
        if isAvatarReady():
            self.__invalidateFLRegenerationKit()
        else:
            g_playerEvents.onAvatarReady += self.__onAvatarReady
        return

    def set_regenerationKit(self, _=None):
        self.__invalidateFLRegenerationKit()
        return

    def onLeaveWorld(self):
        return

    def __onAvatarReady(self):
        g_playerEvents.onAvatarReady -= self.__onAvatarReady
        BigWorld.callback(self._CALLBACK_DELAY, makeCallbackWeak(self.__invalidateFLRegenerationKit))
        return

    def __invalidateFLRegenerationKit(self):
        healPointEnter = {'senderKey': 'healPoint', 
           'isSourceVehicle': None, 
           'isInactivation': (None if not self.regenerationKit['isActive'] else self.regenerationKit['isActive']), 
           'endTime': (self.regenerationKit['endTime']), 
           'duration': (self.regenerationKit['duration'])}
        invalidateVehicleMarkerState(self.entity, healPointEnter, self.regenerationKit, VEHICLE_VIEW_STATE.HEALING, 'invalidateFLRegenerationKit')
        return
