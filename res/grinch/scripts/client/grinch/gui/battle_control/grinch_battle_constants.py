# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/battle_control/grinch_battle_constants.py
from __future__ import absolute_import
from gui.battle_control import battle_constants
from constants_utils import ConstInjector

class VEHICLE_VIEW_STATE(battle_constants.VEHICLE_VIEW_STATE, ConstInjector):
    SONAR = 618970019642690137449562112L
    DART_STUN = 1237940039285380274899124224L
    HEALING_INTERRUPTED = 2475880078570760549798248448L
    BEING_CHASED_BY_MISSILE = 4951760157141521099596496896L
