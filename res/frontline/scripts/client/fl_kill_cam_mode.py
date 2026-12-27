# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/fl_kill_cam_mode.py
from __future__ import absolute_import
from AvatarInputHandler.kill_cam_modes import LookAtKillerMode

class FLLookAtKillerMode(LookAtKillerMode):

    def _canSwitchToAllyVehicle(self):
        return False
