# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_crosshair.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.battle.shared.crosshair import CrosshairPanelContainer
from gui.Scaleform.daapi.view.battle.shared.crosshair.plugins import AimDamagePlugin

class FrontlineAimDamagePlugin(AimDamagePlugin):

    def start(self):
        super(FrontlineAimDamagePlugin, self).start()
        componentSystem = self.sessionProvider.arenaVisitor.getComponentSystem()
        destructibleComponent = getattr(componentSystem, 'destructibleEntityComponent', None)
        if destructibleComponent is not None:
            destructibleComponent.onDestructibleEntityFeedbackReceived += self.__onDestructibleEntityFeedbackReceived
        return

    def stop(self):
        componentSystem = self.sessionProvider.arenaVisitor.getComponentSystem()
        destructibleComponent = getattr(componentSystem, 'destructibleEntityComponent', None)
        if destructibleComponent is not None:
            destructibleComponent.onDestructibleEntityFeedbackReceived -= self.__onDestructibleEntityFeedbackReceived
        return

    def __onDestructibleEntityFeedbackReceived(self, eventID, _, value):
        if eventID in self._DAMAGE_EVENTS:
            self._invalidateAimDamage(*value)
        return


class FrontlineCrosshairPanelContainer(CrosshairPanelContainer):

    def _getPlugins(self):
        plugins = super(FrontlineCrosshairPanelContainer, self)._getPlugins()
        plugins['aimDamage'] = FrontlineAimDamagePlugin
        return plugins
