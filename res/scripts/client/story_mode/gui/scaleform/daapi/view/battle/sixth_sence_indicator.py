# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/sixth_sence_indicator.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.battle.shared.indicators import SixthSenseIndicator
from helpers.dependency import descriptor
from skeletons.gui.battle_session import IBattleSessionProvider

class StoryModeSixthSenseIndicator(SixthSenseIndicator):
    __session = descriptor(IBattleSessionProvider)

    def _isSixthSenseEnabled(self):
        vehicle = self.__session.shared.vehicleState.getControllingVehicle()
        enabled = vehicle and 'SMDetectionDelayObservableComponent' not in vehicle.dynamicComponents
        return enabled
