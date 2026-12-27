# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/prb_control/entities/pre_queue/permissions.py
from __future__ import absolute_import
from gui.prb_control.entities.base.pre_queue.permissions import PreQueuePermissions
from grinch.skeletons.battle_controller import IGrinchController
from helpers import dependency

class GrinchPermissions(PreQueuePermissions):
    grinchCtrl = dependency.descriptor(IGrinchController)

    def canCreateSquad(self):
        canCreateSquad = super(GrinchPermissions, self).canCreateSquad()
        return canCreateSquad and self.grinchCtrl.isAvailable()
