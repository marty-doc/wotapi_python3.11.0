# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/uilogging/vehicle_mechanics/low_charge_shot/logger.py
from __future__ import absolute_import
from uilogging.base.logger import MetricsLogger
from uilogging.constants import CommonLogActions
from uilogging.vehicle_mechanics.low_charge_shot.constants import FEATURE_LOW_CHARGE_SHOT, LOW_CHARGE_SHOT_SCREEN, LowChargeShotItems

class LowChargeShotUILogger(MetricsLogger):

    def __init__(self):
        super(LowChargeShotUILogger, self).__init__(FEATURE_LOW_CHARGE_SHOT)
        return

    def onAlmostFinishedStarted(self):
        self.startAction(CommonLogActions.CLICK)
        return

    def onAlmostFinishedEnded(self):
        self.reset()
        return

    def onAlmostFinishedClicked(self, arenaUniqueID):
        self.stopAction(action=CommonLogActions.CLICK, item=LowChargeShotItems.AIMING_CIRCLE, info=str(arenaUniqueID), parentScreen=LOW_CHARGE_SHOT_SCREEN)
        return
