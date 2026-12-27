# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/LSLootVisualComponent.py
from __future__ import absolute_import
from LSBuffSequencesComponent import LSBuffSequencesComponent
from dyn_components_groups import groupComponent
from xml_config_specs import StrParam

@groupComponent(stateParam=StrParam(default='state'))
class LSLootVisualComponent(LSBuffSequencesComponent):

    def __init__(self, stateParam='state'):
        super(LSLootVisualComponent, self).__init__()
        self._stateParam = stateParam
        return

    def set_lootState(self, prev):
        self._onChangeLootState()
        return

    def _onAvatarReady(self):
        super(LSLootVisualComponent, self)._onAvatarReady()
        self._onChangeLootState()
        return

    def _onChangeLootState(self):
        for animator in self._animators:
            animator.setFloatParam(self._stateParam, self.lootState)

        return
