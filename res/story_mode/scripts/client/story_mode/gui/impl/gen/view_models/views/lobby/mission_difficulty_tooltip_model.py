# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_difficulty_tooltip_model.py
from frameworks.wulf import ViewModel

class MissionDifficultyTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(MissionDifficultyTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getDifficulty(self):
        return self._getString(0)

    def setDifficulty(self, value):
        self._setString(0, value)
        return

    def getIsAutoCompleteCondition(self):
        return self._getBool(1)

    def setIsAutoCompleteCondition(self, value):
        self._setBool(1, value)
        return

    def getIsSelected(self):
        return self._getBool(2)

    def setIsSelected(self, value):
        self._setBool(2, value)
        return

    def getIsLocked(self):
        return self._getBool(3)

    def setIsLocked(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(MissionDifficultyTooltipModel, self)._initialize()
        self._addStringProperty('difficulty', '')
        self._addBoolProperty('isAutoCompleteCondition', False)
        self._addBoolProperty('isSelected', False)
        self._addBoolProperty('isLocked', False)
        return
