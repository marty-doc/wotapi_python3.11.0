# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/prb_control/entities/pre_queue/permissions.py
from __future__ import absolute_import
from fun_random.gui.feature.util.fun_mixins import FunSubModesWatcher
from fun_random.gui.feature.util.fun_wrappers import hasDesiredSubMode
from gui.prb_control.entities.base.pre_queue.permissions import PreQueuePermissions

class FunRandomPermissions(PreQueuePermissions, FunSubModesWatcher):

    @hasDesiredSubMode(defReturn=False)
    def canCreateSquad(self):
        canCreateSquad = super(FunRandomPermissions, self).canCreateSquad()
        return canCreateSquad and self.getDesiredSubMode().isSquadAvailable()
