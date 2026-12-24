# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/mentor_assignment_tooltip_model.py
from frameworks.wulf import ViewModel

class MentorAssignmentTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(MentorAssignmentTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getFullName(self):
        return self._getString(0)

    def setFullName(self, value):
        self._setString(0, value)
        return

    def getHasFreeSkills(self):
        return self._getBool(1)

    def setHasFreeSkills(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(MentorAssignmentTooltipModel, self)._initialize()
        self._addStringProperty('fullName', '')
        self._addBoolProperty('hasFreeSkills', False)
        return
