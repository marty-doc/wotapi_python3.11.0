# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/progressive_reward/progressive_reward_view_model.py
from frameworks.wulf import Array, ViewModel

class ProgressiveRewardViewModel(ViewModel):
    __slots__ = ('onCloseAction', 'onDestroyEvent')

    def __init__(self, properties=4, commands=2):
        super(ProgressiveRewardViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getSteps(self):
        return self._getArray(0)

    def setSteps(self, value):
        self._setArray(0, value)
        return

    def getStepIdx(self):
        return self._getNumber(1)

    def setStepIdx(self, value):
        self._setNumber(1, value)
        return

    def getHardReset(self):
        return self._getBool(2)

    def setHardReset(self, value):
        self._setBool(2, value)
        return

    def getFadeOut(self):
        return self._getBool(3)

    def setFadeOut(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(ProgressiveRewardViewModel, self)._initialize()
        self._addArrayProperty('steps', Array())
        self._addNumberProperty('stepIdx', 0)
        self._addBoolProperty('hardReset', False)
        self._addBoolProperty('fadeOut', False)
        self.onCloseAction = self._addCommand('onCloseAction')
        self.onDestroyEvent = self._addCommand('onDestroyEvent')
        return
