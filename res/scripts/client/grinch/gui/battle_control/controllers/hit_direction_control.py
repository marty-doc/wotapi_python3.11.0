# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/battle_control/controllers/hit_direction_control.py
from __future__ import absolute_import
from gui.battle_control.controllers.hit_direction_ctrl import HitDirectionController, HitDirectionControllerPlayer
from gui.battle_control.controllers.hit_direction_ctrl.pulls import HitDamagePull

class GrinchHitDamagePull(HitDamagePull):
    _MAX_INDICATORS = 3

    @staticmethod
    def maxIndicators():
        return GrinchHitDamagePull._MAX_INDICATORS


class GrinchHitDirectionController(HitDirectionController):
    _DAMAGE_PULL_CLASS = GrinchHitDamagePull


class GrinchHitDirectionControllerPlayer(HitDirectionControllerPlayer):
    pass
