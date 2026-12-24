# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/messenger/formatters/invites.py
from __future__ import absolute_import
from gui.prb_control.formatters.invites import PrbInviteHtmlTextFormatter
from last_stand.skeletons.ls_controller import ILSController
from helpers import dependency

class LSPrbInviteHtmlTextFormatter(PrbInviteHtmlTextFormatter):
    lsCtrl = dependency.descriptor(ILSController)

    def canAcceptInvite(self, invite):
        canAccept = super(LSPrbInviteHtmlTextFormatter, self).canAcceptInvite(invite)
        return canAccept and self.lsCtrl.isAvailable()
