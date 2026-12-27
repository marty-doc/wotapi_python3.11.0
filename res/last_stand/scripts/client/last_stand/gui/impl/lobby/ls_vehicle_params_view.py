# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/lobby/ls_vehicle_params_view.py
from __future__ import absolute_import
from gui.impl.lobby.hangar.presenters.hangar_vehicle_params_presenter import HangarVehicleParamsPresenter
from helpers import dependency
from skeletons.gui.shared import IItemsCache

class LSVehicleParamsPresenter(HangarVehicleParamsPresenter):
    __itemsCache = dependency.descriptor(IItemsCache)

    def _getVehicle(self):
        vehicle = super(LSVehicleParamsPresenter, self)._getVehicle()
        if vehicle:
            return self._removeConsumables(vehicle)
        else:
            return

    def _getDefaultVehicle(self):
        vehicle = super(LSVehicleParamsPresenter, self)._getVehicle()
        if vehicle:
            return self._removeConsumables(vehicle)
        else:
            return

    def _removeConsumables(self, vehicle):
        vehicle = self.__itemsCache.items.getLayoutsVehicleCopy(vehicle)
        vehicle.consumables.setLayout(*([None] * len(vehicle.consumables.layout)))
        vehicle.consumables.setInstalled(*([None] * len(vehicle.consumables.installed)))
        return vehicle
