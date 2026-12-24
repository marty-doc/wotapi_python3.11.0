# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/indicators.py
from __future__ import absolute_import
from gui.battle_control.battle_constants import HIT_INDICATOR_MAX_ON_SCREEN
from gui.Scaleform.daapi.view.battle.shared.indicators import _DamageIndicator
from gui.Scaleform.daapi.view.battle.shared.indicators import SixthSenseIndicator

class LSDamageIndicator(_DamageIndicator):
    _DAMAGE_INDICATOR_SWF = 'last_stand|lastStandBattleDamageIndicatorApp.swf'


def lsCreateDamageIndicator():
    return LSDamageIndicator(HIT_INDICATOR_MAX_ON_SCREEN)


class LSSixthSenseIndicator(SixthSenseIndicator):
    pass
