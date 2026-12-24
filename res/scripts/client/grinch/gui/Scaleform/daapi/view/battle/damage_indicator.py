# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/damage_indicator.py
from __future__ import absolute_import
import BigWorld
from Math import Matrix
from grinch.gui.Scaleform.daapi.view.battle.grinch_hud import GrinchHudComponent
from gui.battle_control.controllers.hit_direction_ctrl import IHitIndicator, HitType
from gui.battle_control.controllers.hit_direction_ctrl.hit_data import HitData
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider

class GrinchDamageIndicator(IHitIndicator, GrinchHudComponent):
    _INDICATOR_DURATION = 3
    sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self, alias):
        super(GrinchDamageIndicator, self).__init__()
        self._alias = alias
        return

    @property
    def alias(self):
        return self._alias

    def getHitType(self):
        return HitType.HIT_DAMAGE

    def destroy(self):
        return

    def getDuration(self):
        return self._INDICATOR_DURATION

    def getBeginAnimationDuration(self):
        return 0

    def setVisible(self, flag):
        return

    def showHitDirection(self, idx, hitData, timeLeft):
        attacker = BigWorld.entity(hitData.getAttackerID())
        matrix = Matrix(attacker.matrix)
        self.hud.addHitDirection(idx, matrix, not hitData.isBlocked())
        return

    def invalidateSettings(self, diff=None):
        return

    def hideHitDirection(self, idx):
        self.hud.hideHitDirection(idx)
        return
