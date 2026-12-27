# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/visual_script_client/enum_types.py
from __future__ import absolute_import
from typing import Any
from visual_script.type import VScriptEnum
from grinch_common.grinch_constants import MissileLauncherStatuses
from visual_script.misc import ASPECT

class MissileLauncherStateEnum(VScriptEnum):

    @classmethod
    def vs_name(cls):
        return 'EMissileLauncherState'

    @classmethod
    def vs_enum(cls):
        return MissileLauncherStatuses

    @classmethod
    def vs_aspects(cls):
        return [ASPECT.CLIENT]
