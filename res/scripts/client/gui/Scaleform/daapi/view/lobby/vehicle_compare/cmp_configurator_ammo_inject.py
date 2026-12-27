# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_ammo_inject.py
from __future__ import absolute_import
from gui.Scaleform.framework.entities.inject_component_adaptor import InjectComponentAdaptor
from gui.impl.gen.view_models.views.lobby.tank_setup.tank_setup_constants import TankSetupConstants
from gui.impl.lobby.vehicle_compare.ammunition_panel import CompareAmmunitionPanelView

class VehicleCompareConfiguratorAmmoInject(InjectComponentAdaptor):

    def update(self):
        self.getInjectView().update()
        return

    def updateShells(self):
        self.getInjectView().updateSection(TankSetupConstants.TOGGLE_SHELLS)
        return

    def updateCamouflage(self):
        self.getInjectView().updateSection(TankSetupConstants.TOGGLE_CAMOUFLAGE)
        return

    def _makeInjectView(self):
        ammunitionPanel = CompareAmmunitionPanelView()
        return ammunitionPanel
