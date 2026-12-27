# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/ls_vehicle_role_helper.py
from __future__ import absolute_import
from last_stand_common.last_stand_constants import ENEMY_ROLE_TAG_PREFIX
_LSROLE_PREFIX_LEN = len(ENEMY_ROLE_TAG_PREFIX)
g_vehicleRoleHelper = None

def getVehicleRole(vehicleType):
    return g_vehicleRoleHelper.getVehicleRole(vehicleType)


class LSVehicleRoleHelper(object):

    def __init__(self, *args, **kwargs):
        super(LSVehicleRoleHelper, self).__init__(*args, **kwargs)
        self.__vehicleRoles = {}
        return

    def getVehicleRole(self, vehicleType):
        compactDescr = vehicleType.compactDescr
        role = self.__vehicleRoles.get(compactDescr)
        if role is not None:
            return self.__getReturnValue(role)
        else:
            role = self.__extractVehicleRole(vehicleType)
            self.__vehicleRoles[compactDescr] = role
            return self.__getReturnValue(role)

    def __extractVehicleRole(self, vehicleType):
        for tag in vehicleType.tags:
            if tag.startswith(ENEMY_ROLE_TAG_PREFIX):
                return tag[_LSROLE_PREFIX_LEN:]

        return ''

    def __getReturnValue(self, role):
        if role is None or role == '':
            return
        return role


g_vehicleRoleHelper = LSVehicleRoleHelper()
