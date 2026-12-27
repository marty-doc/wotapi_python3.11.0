# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/shared/vehicle_mechanics/mechanic_widgets/rocket_accelerator_widget.py
from __future__ import absolute_import
import typing
from gui.Scaleform.daapi.view.meta.RocketAcceleratorIndicatorMeta import RocketAcceleratorIndicatorMeta
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater import VehicleMechanicPassengerUpdater
from gui.veh_mechanics.battle.updaters.mechanics.rocket_accelerator_updater import IRocketAcceleratorView, RocketAcceleratorUpdater
from items.vehicle_mechanics_types import VehicleMechanicKeys
if typing.TYPE_CHECKING:
    from gui.veh_mechanics.battle.updaters.updaters_common import IViewUpdater

class RocketAcceleratorMechanicIndicator(RocketAcceleratorIndicatorMeta, IRocketAcceleratorView):

    def setCount(self, count):
        self.as_setCountS(count)
        return

    def setProgress(self, progress):
        self.as_setProgressS(progress)
        return

    def setState(self, state, isInstantly=False):
        self.as_setStateS(state, isInstantly=isInstantly)
        return

    def setTime(self, time):
        self.as_setTimeS(time)
        return

    def _getViewUpdaters(self):
        return [
         VehicleMechanicPassengerUpdater(VehicleMechanicKeys.ROCKET_ACCELERATION, self),
         RocketAcceleratorUpdater(self)]
