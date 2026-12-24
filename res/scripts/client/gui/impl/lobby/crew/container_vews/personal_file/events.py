# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/crew/container_vews/personal_file/events.py
from gui.impl.lobby.crew.container_vews.common.base_personal_case_events import BasePersonalCaseComponentViewEvents

class PersonalFileComponentViewEvents(BasePersonalCaseComponentViewEvents):

    def __init__(self):
        super(PersonalFileComponentViewEvents, self).__init__()
        self.onIncreaseClick = self._createEvent()
        self.onSkillClick = self._createEvent()
        self.onSetAnimationInProgress = self._createEvent()
        self.onResetClick = self._createEvent()
        self.onWidgetClick = self._createEvent()
        return
