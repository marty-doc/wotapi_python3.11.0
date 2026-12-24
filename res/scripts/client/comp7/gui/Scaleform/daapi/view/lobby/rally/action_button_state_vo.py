# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/rally/action_button_state_vo.py
from __future__ import absolute_import
from gui.impl import backport
from gui.impl.gen import R
from gui.prb_control.settings import UNIT_RESTRICTION
from helpers import dependency
from skeletons.gui.game_control import IComp7Controller

@dependency.replace_none_kwargs(comp7Ctrl=IComp7Controller)
def unitRestrictionsGetter(comp7Ctrl=None):
    return {(UNIT_RESTRICTION.RANK_RESTRICTION): (
                                           backport.text(R.strings.comp7_ext.unit.message.rankRangeRestriction()), {}), 
       (UNIT_RESTRICTION.MODE_OFFLINE): (
                                       backport.text(R.strings.comp7_ext.unit.message.modeOffline()), {})}
