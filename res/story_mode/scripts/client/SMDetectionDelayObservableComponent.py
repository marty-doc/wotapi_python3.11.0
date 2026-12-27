# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/SMDetectionDelayObservableComponent.py
from __future__ import absolute_import
from future.utils import viewitems
from Event import Event
from script_component.DynamicScriptComponent import DynamicScriptComponent
from story_mode_common.story_mode_constants import AwarenessState

class SMDetectionDelayObservableComponent(DynamicScriptComponent):
    onTimersChange = Event()
    onAwarenessStateChanged = Event()

    def __init__(self):
        super(SMDetectionDelayObservableComponent, self).__init__()
        self.timers = {}
        self._state = AwarenessState.NOT_SPOTTED
        return

    def set_timers(self, prevValues):
        self.onTimersChange(prevValues, self.timers)
        if self.timers:
            state = AwarenessState.SPOTTING
        else:
            state = AwarenessState.NOT_SPOTTED
        for key, value in viewitems(self.timers):
            if key not in prevValues:
                if value['spotted']:
                    state = AwarenessState.SPOTTED
            elif not prevValues[key]['spotted'] and value['spotted']:
                state = AwarenessState.SPOTTED

        if state != self._state:
            if not (self._state == AwarenessState.SPOTTED and state == AwarenessState.SPOTTING):
                self._state = state
                self.onAwarenessStateChanged(self._state.value)
        return
