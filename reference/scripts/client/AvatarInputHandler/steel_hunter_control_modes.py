# Embedded file name: scripts/client/AvatarInputHandler/steel_hunter_control_modes.py
from __future__ import absolute_import
from AvatarInputHandler.control_modes import PostMortemControlMode

class SHPostMortemControlMode(PostMortemControlMode):

    def _isPostmortemDelayEnabled(self):
        return False