# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/battle/onboarding_battle_result_view_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class OnboardingBattleResultViewModel(ViewModel):
    __slots__ = ('onContinue', 'onLoaded')

    def __init__(self, properties=2, commands=2):
        super(OnboardingBattleResultViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getCauseText(self):
        return self._getResource(0)

    def setCauseText(self, value):
        self._setResource(0, value)
        return

    def getMissionId(self):
        return self._getNumber(1)

    def setMissionId(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(OnboardingBattleResultViewModel, self)._initialize()
        self._addResourceProperty('causeText', R.invalid())
        self._addNumberProperty('missionId', 0)
        self.onContinue = self._addCommand('onContinue')
        self.onLoaded = self._addCommand('onLoaded')
        return
