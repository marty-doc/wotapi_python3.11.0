# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/crew/container_vews/quick_training/events.py
from gui.impl.lobby.container_views.base.events import ComponentEventsBase

class QuickTrainingViewEvents(ComponentEventsBase):

    def __init__(self):
        super(QuickTrainingViewEvents, self).__init__()
        self.onFreeXpMouseEnter = self._createEvent()
        self.onFreeXpSelected = self._createEvent()
        self.onFreeXpUpdated = self._createEvent()
        self.onFreeXpManualInput = self._createEvent()
        self.onBookMouseEnter = self._createEvent()
        self.onBookSelected = self._createEvent()
        self.onBuyBook = self._createEvent()
        self.onPostProgressionOpen = self._createEvent()
        self.onLearn = self._createEvent()
        self.onCancel = self._createEvent()
        self.onMentoringClick = self._createEvent()
        return
