# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_vehicle.py
from __future__ import absolute_import
import typing
if typing.TYPE_CHECKING:
    from gui.shared.gui_items.Vehicle import Vehicle

class _PostProgressionVehicle(object):
    __slots__ = ('__customVehicle', '__defaultVehicle', '__diffVehicle')

    def __init__(self):
        super(_PostProgressionVehicle, self).__init__()
        self.__customVehicle = None
        self.__defaultVehicle = None
        self.__diffVehicle = None
        return

    def setCustomVehicle(self, value):
        self.__customVehicle = value
        return

    def setDefaultVehicle(self, value):
        self.__defaultVehicle = value
        return

    def setDiffVehicle(self, value):
        self.__diffVehicle = value
        return

    @property
    def defaultItem(self):
        return self.__defaultVehicle

    @property
    def diffItem(self):
        result = self.__diffVehicle or self.__defaultVehicle
        self.__diffVehicle = None
        return result

    @property
    def item(self):
        return self.__customVehicle or self.__defaultVehicle

    def isPresent(self):
        return self.item is not None

    def clear(self):
        self.__customVehicle = None
        self.__defaultVehicle = None
        self.__diffVehicle = None
        return


g_postProgressionVehicle = _PostProgressionVehicle()
