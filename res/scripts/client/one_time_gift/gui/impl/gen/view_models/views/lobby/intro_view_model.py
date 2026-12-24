# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/intro_view_model.py
from frameworks.wulf import ViewModel

class IntroViewModel(ViewModel):
    __slots__ = ('onContinue', 'onClose')

    def __init__(self, properties=2, commands=2):
        super(IntroViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getEndTime(self):
        return self._getNumber(0)

    def setEndTime(self, value):
        self._setNumber(0, value)
        return

    def getShowAnimation(self):
        return self._getBool(1)

    def setShowAnimation(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(IntroViewModel, self)._initialize()
        self._addNumberProperty('endTime', 0)
        self._addBoolProperty('showAnimation', False)
        self.onContinue = self._addCommand('onContinue')
        self.onClose = self._addCommand('onClose')
        return
