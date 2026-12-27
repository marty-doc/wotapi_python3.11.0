# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/cgf_components/vehicle_highlight.py
from __future__ import absolute_import
import BigWorld, CGF, GenericComponents
from aih_constants import CTRL_MODES, CTRL_MODE_NAME
from constants import IS_CLIENT
if IS_CLIENT:
    from Avatar import PlayerAvatar
else:

    class PlayerAvatar(object):
        pass


class VehicleHighlightSystem(CGF.System):
    AvatarActivated = CGF.ActivateReaction(CGF.ReactRo(PlayerAvatar), CGF.Ro(GenericComponents.ControlModeStatus))
    AvatarDeactivated = CGF.DeactivateReaction(CGF.ReactRo(PlayerAvatar), CGF.Ro(GenericComponents.ControlModeStatus))
    Reactions = CGF.Reactions(AvatarActivated, AvatarDeactivated)

    def update(self):
        for _, controlModeStatus in self.reaction(self.AvatarDeactivated):
            self.onRemoved(controlModeStatus)

        for _, controlModeStatus in self.reaction(self.AvatarActivated):
            self.onAdded(controlModeStatus)

        return

    def onAdded(self, controlModeStatus):
        if controlModeStatus.mode == CTRL_MODES.index(CTRL_MODE_NAME.VIDEO):
            BigWorld.wg_setHideEdges(True)
        return

    def onRemoved(self, controlModeStatus):
        if controlModeStatus.mode == CTRL_MODES.index(CTRL_MODE_NAME.VIDEO):
            BigWorld.wg_setHideEdges(False)
        return
