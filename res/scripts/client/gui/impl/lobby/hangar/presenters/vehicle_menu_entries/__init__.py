# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/__init__.py
from __future__ import absolute_import
from CurrentVehicle import g_currentVehicle

def isVehicleUnavailable():
    return g_currentVehicle.item.isInBattle or g_currentVehicle.item.isInPrebattle
