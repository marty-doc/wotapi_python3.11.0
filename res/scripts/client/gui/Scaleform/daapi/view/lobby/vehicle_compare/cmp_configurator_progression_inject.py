# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_progression_inject.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.lobby.vehicle_compare import cmp_helpers
from gui.Scaleform.framework.entities.inject_component_adaptor import InjectComponentAdaptor
from gui.impl.lobby.vehicle_compare.modifications_panel import CompareModificationsPanelView
from gui.impl.lobby.vehicle_compare.upgrades_panel import CompareUpgradesPanelView

class VehicleCompareConfiguratorProgressionInject(InjectComponentAdaptor):

    def update(self):
        self.getInjectView().update()
        return

    def _makeInjectView(self):
        vehicle = cmp_helpers.getCmpConfiguratorMainView().getCurrentVehicleItem()
        if vehicle.getItem().postProgression.isVehSkillTree():
            return CompareUpgradesPanelView()
        return CompareModificationsPanelView()
