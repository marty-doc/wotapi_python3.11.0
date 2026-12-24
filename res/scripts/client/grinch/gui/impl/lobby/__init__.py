# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/impl/lobby/__init__.py
from __future__ import absolute_import
from grinch.gui.prb_control.settings import GRINCH_UNIT_RESTRICTION
from gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo import _EXT_INVALID_UNIT_MESSAGE_GETTERS
from gui.impl import backport
from helpers import i18n
from gui.impl.gen import R

def _getGrinchRestrictions():
    return {(GRINCH_UNIT_RESTRICTION.ROLE_FULL): (
                                           i18n.makeString(backport.text(R.strings.platoon.grinch.restrictions.roleFull())), {})}


def registerGrinchUnitRestrictionMessages():
    if _getGrinchRestrictions not in _EXT_INVALID_UNIT_MESSAGE_GETTERS:
        _EXT_INVALID_UNIT_MESSAGE_GETTERS.append(_getGrinchRestrictions)
    return
