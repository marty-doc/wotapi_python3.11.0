# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/learning_results_component_model.py
from gui.impl.gen.view_models.views.lobby.crew.components.component_base_model import ComponentBaseModel

class LearningResultsComponentModel(ComponentBaseModel):
    __slots__ = ('learn', 'cancel')

    def __init__(self, properties=3, commands=2):
        super(LearningResultsComponentModel, self).__init__(properties=properties, commands=commands)
        return

    def getCrewXpAmount(self):
        return self._getNumber(1)

    def setCrewXpAmount(self, value):
        self._setNumber(1, value)
        return

    def getPersonalXpAmount(self):
        return self._getNumber(2)

    def setPersonalXpAmount(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(LearningResultsComponentModel, self)._initialize()
        self._addNumberProperty('crewXpAmount', 0)
        self._addNumberProperty('personalXpAmount', 0)
        self.learn = self._addCommand('learn')
        self.cancel = self._addCommand('cancel')
        return
