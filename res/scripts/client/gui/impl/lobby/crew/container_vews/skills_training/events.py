# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/crew/container_vews/skills_training/events.py
from gui.impl.lobby.container_views.base.events import ComponentEventsBase

class SkillsTrainingComponentViewEvents(ComponentEventsBase):

    def __init__(self):
        super(SkillsTrainingComponentViewEvents, self).__init__()
        self.onSkillHover = self._createEvent()
        self.onSkillOut = self._createEvent()
        self.onSkillClick = self._createEvent()
        self.onTrain = self._createEvent()
        self.onCancel = self._createEvent()
        self.onClose = self._createEvent()
        return
