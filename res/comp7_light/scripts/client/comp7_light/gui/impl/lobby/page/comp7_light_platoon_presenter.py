# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_platoon_presenter.py
from __future__ import absolute_import
from gui.ClientUpdateManager import g_clientUpdateManager
from gui.impl.lobby.page.platoon_presenter import PlatoonPresenter
from helpers import dependency
from skeletons.gui.game_control import IComp7LightController, IPlatoonController

class Comp7LightPlatoonPresenter(PlatoonPresenter):
    __comp7LightController = dependency.descriptor(IComp7LightController)
    __platoonController = dependency.descriptor(IPlatoonController)

    def _getEvents(self):
        return super(Comp7LightPlatoonPresenter, self)._getEvents() + (
         (
          self.__comp7LightController.onModeConfigChanged, self._onUpdatePlatoon),)

    def _initialize(self, *args, **kwargs):
        super(Comp7LightPlatoonPresenter, self)._initialize(args, kwargs)
        g_clientUpdateManager.addCallbacks({'inventory.1': (self._onInventoryUpdate)})
        return

    def _finalize(self):
        g_clientUpdateManager.removeObjectCallbacks(self)
        super(Comp7LightPlatoonPresenter, self)._finalize()
        return

    def _onInventoryUpdate(self, *args):
        self._onUpdatePlatoon()
        return
