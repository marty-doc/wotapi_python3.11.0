# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/public/mechanic_models.py
from __future__ import absolute_import
import typing
from constants import LowChargeShotVisualState
from gui.shared.utils.decorators import ReprInjector
from vehicles.mechanics.mechanic_states import IMechanicState

@ReprInjector.simple('visualState', 'fullShotChangeTime')
class LowChargeShotPublicMechanicState(typing.NamedTuple('LowChargeShotPublicMechanicState', (
 (
  'visualState', LowChargeShotVisualState),
 (
  'fullShotChangeTime', float),
 (
  'almostFinishedTime', float))), IMechanicState):

    @classmethod
    def fromComponentStatus(cls, state, params):
        return cls(state.visualState, state.fullShotChangeTime, params.almostFinishedTime)

    def isTransition(self, other):
        return self.visualState != other.visualState
