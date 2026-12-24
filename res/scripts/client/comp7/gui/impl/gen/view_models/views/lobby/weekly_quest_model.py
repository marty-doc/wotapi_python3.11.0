# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quest_model.py
from gui.impl.gen.view_models.views.lobby.user_missions.widget.widget_quest_model import WidgetQuestModel

class WeeklyQuestModel(WidgetQuestModel):
    __slots__ = ()

    def __init__(self, properties=16, commands=0):
        super(WeeklyQuestModel, self).__init__(properties=properties, commands=commands)
        return

    def getQuestNumber(self):
        return self._getNumber(15)

    def setQuestNumber(self, value):
        self._setNumber(15, value)
        return

    def _initialize(self):
        super(WeeklyQuestModel, self)._initialize()
        self._addNumberProperty('questNumber', 0)
        return
