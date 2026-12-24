# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/cgf_common/cgf_helpers.py
from __future__ import absolute_import
import typing, CGF
from constants import IS_EDITOR, IS_CGF_DUMP
if IS_EDITOR or IS_CGF_DUMP:

    class Vehicle(object):
        pass


else:
    from Vehicle import Vehicle

def getVehicleEntityByVehicleGameObject(vehicleGameObject):
    return vehicleGameObject.findWrite(Vehicle)


def tryActivateGameObject(gameObject):
    if not gameObject:
        return
    gameObject.activate()
    return


def tryDeactivateGameObject(gameObject):
    if not gameObject:
        return
    gameObject.deactivate()
    return
