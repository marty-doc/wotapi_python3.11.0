# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/secondary_objective.py
from __future__ import absolute_import
import typing
from gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models import TextClientModel

class SecondaryObjectiveClientModel(TextClientModel):
    __slots__ = ('id', 'header', 'subheader', 'startSound', 'icon', 'countdownTimer',
                 'countdownSound', 'successSound', 'failureSound')

    def __init__(self, id, header, subheader, startSound, icon, countdownTimer, countdownSound, successSound, failureSound):
        super(SecondaryObjectiveClientModel, self).__init__()
        self.id = id
        self.header = header
        self.subheader = subheader
        self.startSound = startSound
        self.icon = icon
        self.countdownTimer = countdownTimer
        self.countdownSound = countdownSound
        self.successSound = successSound
        self.failureSound = failureSound
        return

    def getHeader(self, params):
        return self._getPluralText(self.header, params)

    def getSubheader(self):
        return self._getText(self.subheader)

    def __repr__(self):
        return '<SecondaryObjectiveClientModel>: id=%s, header=%s, subheader=%s, startSound=%s, icon=%s, remindTimers=%s, countdownSound=%s, successSound=%s, failureSound=%s' % (
         self.id, self.header, self.subheader, self.startSound, self.icon, self.countdownTimer,
         self.countdownSound, self.successSound, self.failureSound)
