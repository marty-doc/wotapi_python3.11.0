# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_light/scripts/client/comp7_light/gui/prb_control/entities/pre_queue/permissions.py
from __future__ import absolute_import
from gui.prb_control.entities.base.pre_queue.permissions import PreQueuePermissions
from helpers import dependency
from skeletons.gui.game_control import IComp7LightController

class Comp7LightPermissions(PreQueuePermissions):
    __comp7LightController = dependency.descriptor(IComp7LightController)

    def canCreateSquad(self):
        if not self.__comp7LightController.hasSuitableVehicles():
            return False
        return super(Comp7LightPermissions, self).canCreateSquad()
