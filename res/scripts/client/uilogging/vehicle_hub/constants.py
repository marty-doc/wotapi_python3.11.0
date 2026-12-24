# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/uilogging/vehicle_hub/constants.py
from __future__ import absolute_import
from enum import Enum
TIME_LIMIT = 2

class Features(str, Enum):
    ARMOR_INSPECTOR = 'armor_inspector'


class Tabs(str, Enum):
    ARMOR_TAB = 'armor_tab'


class LogItems(str, Enum):
    ARMOR_TOOLTIP = 'armor_tooltip'


class LogActions(str, Enum):
    OPEN = 'open'
    CLOSE = 'close'
    CLICK = 'click'
    TOOLTIP_ACTION = 'watched'
    EXPAND = 'expand'
    COLLAPSE = 'collapse'
