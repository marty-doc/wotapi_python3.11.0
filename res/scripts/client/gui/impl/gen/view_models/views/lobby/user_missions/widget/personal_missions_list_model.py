# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/personal_missions_list_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.user_missions.widget.personal_mission_model import PersonalMissionModel

class PersonalMissionsListModel(ViewModel):
    __slots__ = ('onClick', 'onMarkAsViewed')

    def __init__(self, properties=2, commands=2):
        super(PersonalMissionsListModel, self).__init__(properties=properties, commands=commands)
        return

    def getMissions(self):
        return self._getArray(0)

    def setMissions(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getMissionsType():
        return PersonalMissionModel

    def getReadyForAnimations(self):
        return self._getBool(1)

    def setReadyForAnimations(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(PersonalMissionsListModel, self)._initialize()
        self._addArrayProperty('missions', Array())
        self._addBoolProperty('readyForAnimations', False)
        self.onClick = self._addCommand('onClick')
        self.onMarkAsViewed = self._addCommand('onMarkAsViewed')
        return
