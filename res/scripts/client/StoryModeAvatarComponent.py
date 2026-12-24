# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/StoryModeAvatarComponent.py
from __future__ import absolute_import
from Event import Event
from script_component.ScriptComponent import ScriptComponent

class StoryModeAvatarComponent(ScriptComponent):
    onSMAbilityWrongPoint = Event()
    onPositionValidChanged = Event()

    def set_wrongApplicationPoint(self, _):
        self.onSMAbilityWrongPoint(self.wrongApplicationPoint)
        return

    def set_isPositionValid(self, prevValue):
        self.onPositionValidChanged()
        return

    def checkPositionForEquipment(self, equipmentId, position):
        self.cell.checkPositionForEquipment(equipmentId, position)
        return
