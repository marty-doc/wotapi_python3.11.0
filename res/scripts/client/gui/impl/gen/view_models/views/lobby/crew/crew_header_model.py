# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/crew_header_model.py
from gui.impl.gen.view_models.views.lobby.crew.idle_crew_bonus import IdleCrewBonus

class CrewHeaderModel(IdleCrewBonus):
    __slots__ = ('onCrewOperationsClick', 'onAccelerateCrewTrainingToggle', 'onIdleCrewBonusToggle')

    def __init__(self, properties=3, commands=3):
        super(CrewHeaderModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsAccelerateCrewTrainingActive(self):
        return self._getBool(1)

    def setIsAccelerateCrewTrainingActive(self, value):
        self._setBool(1, value)
        return

    def getIsAccelerateCrewTrainingAvailable(self):
        return self._getBool(2)

    def setIsAccelerateCrewTrainingAvailable(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(CrewHeaderModel, self)._initialize()
        self._addBoolProperty('isAccelerateCrewTrainingActive', False)
        self._addBoolProperty('isAccelerateCrewTrainingAvailable', False)
        self.onCrewOperationsClick = self._addCommand('onCrewOperationsClick')
        self.onAccelerateCrewTrainingToggle = self._addCommand('onAccelerateCrewTrainingToggle')
        self.onIdleCrewBonusToggle = self._addCommand('onIdleCrewBonusToggle')
        return
