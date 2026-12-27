# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/OwnVehicle.py
from __future__ import absolute_import
import logging, typing, BigWorld, BattleReplay
from OwnVehicleBase import OwnVehicleBase
if typing.TYPE_CHECKING:
    from Avatar import PlayerAvatar
_logger = logging.getLogger(__name__)

class OwnVehicle(OwnVehicleBase):

    def initialUpdate(self, force=False):
        super(OwnVehicle, self).initialUpdate(force=force)
        _logger.info('[%d] initialUpdate force=%s result=%s', self.entity.id, force, self.isInitialUpdated)
        return

    def _avatar(self):
        avatar = BigWorld.player()
        if avatar.isObserver() and BattleReplay.isServerSideReplay():
            attachedVehicle = avatar.getVehicleAttached()
            if not attachedVehicle or attachedVehicle.id != self.entity.id:
                return None
        return avatar

    def _doLog(self, msg):
        _logger.debug(msg)
        return

    def _serverTime(self):
        return BigWorld.serverTime()

    def _entities(self):
        return BigWorld.entities
