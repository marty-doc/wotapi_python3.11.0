# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/pve_base/base/settings_model.py
from __future__ import absolute_import
from enum import IntEnum
from pve_battle_hud import WidgetType

class BaseWidgetSettingsModel(object):
    __slots__ = ('id', 'type', 'state')

    def __init__(self, id, type, state):
        super(BaseWidgetSettingsModel, self).__init__()
        self.id = id
        self.type = WidgetType(type)
        self.state = state
        return

    def setState(self, state):
        self.state = state
        return
