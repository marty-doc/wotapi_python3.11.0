# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/hangar/battle_matters_entry_point.py
from __future__ import absolute_import
from gui.Scaleform.framework.entities.inject_component_adaptor import InjectComponentAdaptor
from gui.impl.lobby.battle_matters.battle_matters_entry_point_view import BattleMattersEntryPointView
from shared_utils import nextTick

class BattleMattersEntryPoint(InjectComponentAdaptor):

    @nextTick
    def _createInjectView(self, *args):
        super(BattleMattersEntryPoint, self)._createInjectView(*args)
        return

    def _makeInjectView(self):
        return BattleMattersEntryPointView()
