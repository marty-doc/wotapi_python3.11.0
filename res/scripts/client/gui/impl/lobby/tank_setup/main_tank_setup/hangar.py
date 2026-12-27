# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/tank_setup/main_tank_setup/hangar.py
from BWUtil import AsyncReturn
from wg_async import wg_async
from gui.impl.lobby.tank_setup.intro_ammunition_setup_view import showIntro
from gui.impl.lobby.tank_setup.main_tank_setup.base import MainTankSetupView

class HangarMainTankSetupView(MainTankSetupView):
    __slots__ = ()

    @property
    def currentInteractor(self):
        selectedView = self.getCurrentSubView()
        if selectedView:
            return selectedView.getInteractor()
        else:
            return

    @wg_async
    def _doSwitch(self, setupName, slotID):
        yield showIntro(setupName)
        if self._viewModel is not None:
            yield super(HangarMainTankSetupView, self)._doSwitch(setupName, slotID)
        raise AsyncReturn(None)
        return
