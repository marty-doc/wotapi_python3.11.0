# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/visual_script/commendations_common.py
from __future__ import absolute_import
import typing
from live_tags_constants import LIVE_TAG_TYPES
from visual_script.type import VScriptEnum

class LiveTagTypes(VScriptEnum):

    @classmethod
    def vs_name(cls):
        return 'LiveTagTypesT'

    @classmethod
    def vs_enum(cls):
        return LIVE_TAG_TYPES
