# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/lobby/hangar/presenters/comp7_optional_devices_assistant_presenter.py
from __future__ import absolute_import
import typing
from frameworks_common.state_machine import visitor
from gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter import _OptionalDevicesObserver, OptionalDevicesAssistantPresenter
if typing.TYPE_CHECKING:
    from gui.lobby_state_machine.lobby_state_machine import LobbyStateMachine
    from frameworks_common.state_machine import State

class _Comp7OptionalDevicesObserver(_OptionalDevicesObserver):

    def isObservingState(self, state):
        from comp7.gui.impl.lobby.hangar.states import Comp7EquipmentLoadoutState
        lsm = state.getMachine()
        return visitor.isDescendantOf(state, lsm.getStateByCls(Comp7EquipmentLoadoutState)) or state.getStateID() == Comp7EquipmentLoadoutState.STATE_ID


class Comp7OptionalDevicesAssistantPresenter(OptionalDevicesAssistantPresenter):
    _STATES_OBSERVER = _Comp7OptionalDevicesObserver
