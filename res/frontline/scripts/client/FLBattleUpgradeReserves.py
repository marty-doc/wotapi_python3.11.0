# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/FLBattleUpgradeReserves.py
from __future__ import absolute_import
import BigWorld
from ReservesEvents import randomReservesEvents

class FLBattleUpgradeReserves(BigWorld.DynamicScriptComponent):

    def onEnterWorld(self, *args):
        return

    def onLeaveWorld(self, *args):
        return

    def set_upgradeReadinessTime(self, _):
        vehicle = self.entity
        if vehicle.id == BigWorld.player().playerVehicleID:
            randomReservesEvents.onUpdate(self.upgradeReadinessTime.totalTime, self.upgradeReadinessTime.reason)
        return
