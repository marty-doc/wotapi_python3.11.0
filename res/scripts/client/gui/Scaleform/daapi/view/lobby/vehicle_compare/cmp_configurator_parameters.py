# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_parameters.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters import VehicleParameters, VehPreviewParamsDataProvider
from gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS import TOOLTIPS_CONSTANTS

class _CmpCacheWrapper(object):

    def __init__(self):
        super(_CmpCacheWrapper, self).__init__()
        self.__vehicle = None
        self.__defaultVehicle = None
        return

    def setVehicle(self, value):
        self.__vehicle = value
        return

    def setDefaultVehicle(self, value):
        self.__defaultVehicle = value
        return

    @property
    def item(self):
        return self.__vehicle

    @property
    def defaultItem(self):
        return self.__defaultVehicle

    def isPresent(self):
        return self.__vehicle is not None

    def dispose(self):
        self.__vehicle = None
        self.__defaultVehicle = None
        return


class VehicleCompareParameters(VehicleParameters):

    def __init__(self):
        super(VehicleCompareParameters, self).__init__()
        self.__vehWrapper = _CmpCacheWrapper()
        return

    def init(self, vehicle, initialVehicle=None):
        self.__vehWrapper.setVehicle(vehicle)
        if initialVehicle:
            self.__vehWrapper.setDefaultVehicle(initialVehicle)
        self.update()
        return

    def getVehicle(self):
        return self.__vehWrapper.item

    def _createDataProvider(self):
        return VehPreviewParamsDataProvider(TOOLTIPS_CONSTANTS.VEHICLE_CMP_PARAMETERS)

    def _dispose(self):
        self.__vehWrapper.dispose()
        self.__vehWrapper = None
        super(VehicleCompareParameters, self)._dispose()
        return

    def _getVehicleCache(self):
        return self.__vehWrapper
