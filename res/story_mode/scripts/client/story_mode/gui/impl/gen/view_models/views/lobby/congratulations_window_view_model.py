# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/congratulations_window_view_model.py
from frameworks.wulf import ViewModel

class CongratulationsWindowViewModel(ViewModel):
    __slots__ = ('onClose', 'onLoaded')

    def __init__(self, properties=5, commands=2):
        super(CongratulationsWindowViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsCloseVisible(self):
        return self._getBool(0)

    def setIsCloseVisible(self, value):
        self._setBool(0, value)
        return

    def getIsOnboarding(self):
        return self._getBool(1)

    def setIsOnboarding(self, value):
        self._setBool(1, value)
        return

    def getMedalName(self):
        return self._getString(2)

    def setMedalName(self, value):
        self._setString(2, value)
        return

    def getBadgeId(self):
        return self._getNumber(3)

    def setBadgeId(self, value):
        self._setNumber(3, value)
        return

    def getMissionId(self):
        return self._getNumber(4)

    def setMissionId(self, value):
        self._setNumber(4, value)
        return

    def _initialize(self):
        super(CongratulationsWindowViewModel, self)._initialize()
        self._addBoolProperty('isCloseVisible', False)
        self._addBoolProperty('isOnboarding', False)
        self._addStringProperty('medalName', '')
        self._addNumberProperty('badgeId', 0)
        self._addNumberProperty('missionId', 0)
        self.onClose = self._addCommand('onClose')
        self.onLoaded = self._addCommand('onLoaded')
        return
