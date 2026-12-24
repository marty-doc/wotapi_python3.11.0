# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/hangar/prestige_hangar_entry_point_inject.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.meta.PrestigeProgressInjectMeta import PrestigeProgressInjectMeta
from gui.Scaleform.framework.entities.inject_component_adaptor import InjectComponentAdaptor
from gui.impl.lobby.prestige.prestige_hangar_entry_point_view import PrestigeHangarEntryPointView
from gui.prb_control.entities.listener import IGlobalListener
from shared_utils import nextTick

class PrestigeHangarEntryPointInject(InjectComponentAdaptor, PrestigeProgressInjectMeta, IGlobalListener):

    @nextTick
    def _createInjectView(self, *args):
        if self._isDAAPIInited():
            super(PrestigeHangarEntryPointInject, self)._createInjectView(*args)
        return

    def _makeInjectView(self, *args):
        return PrestigeHangarEntryPointView()
