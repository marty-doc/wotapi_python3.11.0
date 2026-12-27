# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/SMSound3DObjectComponent.py
from __future__ import absolute_import
import typing, SoundGroups
from script_component.DynamicScriptComponent import DynamicScriptComponent

class SMSound3DObjectComponent(DynamicScriptComponent):
    _SOUND_OBJ_NAME_PATTERN = 'SMSound3DObjectComponent_{}'

    def __init__(self):
        super(SMSound3DObjectComponent, self).__init__()
        self._soundObject = SoundGroups.g_instance.WWgetSoundObject(self._SOUND_OBJ_NAME_PATTERN.format(self.entity.id), self.entity.matrix)
        return

    def onDestroy(self):
        self._soundObject.stopAll()
        self._soundObject = None
        super(SMSound3DObjectComponent, self).onDestroy()
        return

    @property
    def soundObject(self):
        return self._soundObject
