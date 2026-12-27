# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_vehicle.py


class _EasyTankEquipCopyVehicle(object):
    __slots__ = ('__vehicle', )

    def __init__(self):
        super(_EasyTankEquipCopyVehicle, self).__init__()
        self.__vehicle = None
        return

    def setVehicle(self, value):
        self.__vehicle = value
        return

    @property
    def item(self):
        return self.__vehicle

    def isPresent(self):
        return self.__vehicle is not None

    def clear(self):
        self.__vehicle = None
        return


g_easyTankEquipCopyVehicle = _EasyTankEquipCopyVehicle()
