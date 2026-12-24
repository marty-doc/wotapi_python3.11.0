# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/battle_control/controllers/callout_ctrl.py
from __future__ import absolute_import
from gui.battle_control.controllers.callout_ctrl import CalloutController

class GrinchCalloutController(CalloutController):

    def _openRadialMenu(self):
        return


def createCalloutController(setup):
    return GrinchCalloutController(setup)
