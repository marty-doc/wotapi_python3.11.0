# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_technique_prestige_injects.py
from __future__ import absolute_import
from gui.Scaleform.framework.entities.inject_component_adaptor import InjectComponentAdaptor
from gui.impl.lobby.prestige.prestige_profile_technique_views import PrestigeProfileTechniqueView, PrestigeProfileTechniqueEmblemView
from gui.prb_control.entities.listener import IGlobalListener

class CommonPrestigeInject(InjectComponentAdaptor, IGlobalListener):

    def setDatabaseID(self, value):
        self._injectView.setDatabaseID(value)
        return

    def setSelectedVehicleIntCD(self, value):
        self._injectView.setSelectedVehicleIntCD(value)
        return

    def _makeInjectView(self):
        raise NotImplementedError
        return


class ProfileTechniquePrestigeInject(CommonPrestigeInject):

    def _makeInjectView(self):
        return PrestigeProfileTechniqueView()


class ProfileTechniquePrestigeEmblemInject(CommonPrestigeInject):

    def _makeInjectView(self):
        return PrestigeProfileTechniqueEmblemView()
