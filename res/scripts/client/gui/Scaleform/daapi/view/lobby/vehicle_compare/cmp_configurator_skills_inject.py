# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_skills_inject.py
from __future__ import absolute_import
from gui.Scaleform.framework.entities.inject_component_adaptor import InjectComponentAdaptor
from gui.impl.lobby.vehicle_compare.skills_panel import CompareSkillsPanelView

class VehicleCompareConfiguratorSkillsInject(InjectComponentAdaptor):

    def _makeInjectView(self):
        skillsPanel = CompareSkillsPanelView()
        return skillsPanel

    def onCrewSkillUpdated(self):
        self.getInjectView().onCrewSkillUpdated()
        return
