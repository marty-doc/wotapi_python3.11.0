# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_overlap_controller.py
from __future__ import absolute_import
from gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl import OverlapCtrlMixin
from fun_random.gui.impl.lobby.hangar.states import DefaultFunRandomHangarState

class FunRandomOverlapCtrlMixin(OverlapCtrlMixin):

    def _onVisibleRouteChanged(self, routeInfo):
        defaultState = self._lobbyStateMachine.getStateByCls(DefaultFunRandomHangarState)
        self._isInHangar = routeInfo.state == defaultState
        self._updateViewModelIfNeeded()
        return
