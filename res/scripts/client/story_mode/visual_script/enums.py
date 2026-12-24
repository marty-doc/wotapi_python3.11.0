# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/visual_script/enums.py
from __future__ import absolute_import
import typing
from visual_script.type import VScriptEnum
from visual_script import ASPECT
from story_mode_common.story_mode_constants import AwarenessState

class SMAwarenessStateEnum(VScriptEnum):

    @classmethod
    def slotType(cls):
        return 'ESMAwarenessStateEnum'

    @classmethod
    def vs_enum(cls):
        return AwarenessState

    @classmethod
    def vs_aspects(cls):
        return [
         ASPECT.CLIENT]
