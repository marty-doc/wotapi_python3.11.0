# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/customization_tasks_model.py
from frameworks.wulf import ViewModel

class CustomizationTasksModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(CustomizationTasksModel, self).__init__(properties=properties, commands=commands)
        return

    def getIconKey(self):
        return self._getString(0)

    def setIconKey(self, value):
        self._setString(0, value)
        return

    def getDescription(self):
        return self._getString(1)

    def setDescription(self, value):
        self._setString(1, value)
        return

    def getCurrentProgress(self):
        return self._getNumber(2)

    def setCurrentProgress(self, value):
        self._setNumber(2, value)
        return

    def getDelta(self):
        return self._getNumber(3)

    def setDelta(self, value):
        self._setNumber(3, value)
        return

    def getMaxProgress(self):
        return self._getNumber(4)

    def setMaxProgress(self, value):
        self._setNumber(4, value)
        return

    def getCustomizationId(self):
        return self._getNumber(5)

    def setCustomizationId(self, value):
        self._setNumber(5, value)
        return

    def getProgressionLevel(self):
        return self._getNumber(6)

    def setProgressionLevel(self, value):
        self._setNumber(6, value)
        return

    def _initialize(self):
        super(CustomizationTasksModel, self)._initialize()
        self._addStringProperty('iconKey', '')
        self._addStringProperty('description', '')
        self._addNumberProperty('currentProgress', 0)
        self._addNumberProperty('delta', 0)
        self._addNumberProperty('maxProgress', 0)
        self._addNumberProperty('customizationId', 0)
        self._addNumberProperty('progressionLevel', 0)
        return
