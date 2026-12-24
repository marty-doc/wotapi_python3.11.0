# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/progress_counter.py
from __future__ import absolute_import
import typing
from gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models import TextClientModel

class ProgressCounterClientModel(TextClientModel):
    __slots__ = ('id', 'header', 'icon')

    def __init__(self, id, header, icon):
        super(ProgressCounterClientModel, self).__init__()
        self.id = id
        self.header = header
        self.icon = icon
        return

    def getHeader(self, params):
        return self._getPluralText(self.header, params)

    def __repr__(self):
        return '<ProgressCounterClientModel>: id=%s, header=%s, icon=%s' % (
         self.id, self.header, self.icon)
