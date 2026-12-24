# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/visual_script/ability_common.py
from __future__ import absolute_import
import typing
from constants import EQUIPMENT_STAGES, EQUIPMENT_ERROR_STATES
from visual_script.type import VScriptEnum

class Stage(VScriptEnum):

    @classmethod
    def vs_name(cls):
        return 'EquipmentStagesT'

    @classmethod
    def vs_enum(cls):
        return EQUIPMENT_STAGES


class EquipmentErrorState(VScriptEnum):

    @classmethod
    def vs_name(cls):
        return 'EquipmentErrorStatesT'

    @classmethod
    def vs_enum(cls):
        return EQUIPMENT_ERROR_STATES
