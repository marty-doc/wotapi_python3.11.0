# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quest_progress_model.py
from frameworks.wulf import ViewModel

class Comp7CustomizationQuestProgressModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=9, commands=0):
        super(Comp7CustomizationQuestProgressModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsCompleted(self):
        return self._getBool(0)

    def setIsCompleted(self, value):
        self._setBool(0, value)
        return

    def getCurrentProgress(self):
        return self._getNumber(1)

    def setCurrentProgress(self, value):
        self._setNumber(1, value)
        return

    def getTotalProgress(self):
        return self._getNumber(2)

    def setTotalProgress(self, value):
        self._setNumber(2, value)
        return

    def getEarned(self):
        return self._getNumber(3)

    def setEarned(self, value):
        self._setNumber(3, value)
        return

    def getDescription(self):
        return self._getString(4)

    def setDescription(self, value):
        self._setString(4, value)
        return

    def getIconKey(self):
        return self._getString(5)

    def setIconKey(self, value):
        self._setString(5, value)
        return

    def getCustomizationId(self):
        return self._getNumber(6)

    def setCustomizationId(self, value):
        self._setNumber(6, value)
        return

    def getCustomizationIconKey(self):
        return self._getString(7)

    def setCustomizationIconKey(self, value):
        self._setString(7, value)
        return

    def getProgressionLevel(self):
        return self._getNumber(8)

    def setProgressionLevel(self, value):
        self._setNumber(8, value)
        return

    def _initialize(self):
        super(Comp7CustomizationQuestProgressModel, self)._initialize()
        self._addBoolProperty('isCompleted', False)
        self._addNumberProperty('currentProgress', 0)
        self._addNumberProperty('totalProgress', 0)
        self._addNumberProperty('earned', 0)
        self._addStringProperty('description', '')
        self._addStringProperty('iconKey', '')
        self._addNumberProperty('customizationId', 0)
        self._addStringProperty('customizationIconKey', '')
        self._addNumberProperty('progressionLevel', 0)
        return
