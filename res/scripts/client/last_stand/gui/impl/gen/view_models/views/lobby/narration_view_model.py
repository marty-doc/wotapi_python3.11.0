# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/narration_view_model.py
from frameworks.wulf import ViewModel

class NarrationViewModel(ViewModel):
    __slots__ = ('onClose', 'onSlide', 'onVoiceoverToggle')

    def __init__(self, properties=4, commands=3):
        super(NarrationViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getSlideNumber(self):
        return self._getNumber(0)

    def setSlideNumber(self, value):
        self._setNumber(0, value)
        return

    def getIsNextDisabled(self):
        return self._getBool(1)

    def setIsNextDisabled(self, value):
        self._setBool(1, value)
        return

    def getIsPrevDisabled(self):
        return self._getBool(2)

    def setIsPrevDisabled(self, value):
        self._setBool(2, value)
        return

    def getIsVoiceoverActive(self):
        return self._getBool(3)

    def setIsVoiceoverActive(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(NarrationViewModel, self)._initialize()
        self._addNumberProperty('slideNumber', 0)
        self._addBoolProperty('isNextDisabled', False)
        self._addBoolProperty('isPrevDisabled', False)
        self._addBoolProperty('isVoiceoverActive', False)
        self.onClose = self._addCommand('onClose')
        self.onSlide = self._addCommand('onSlide')
        self.onVoiceoverToggle = self._addCommand('onVoiceoverToggle')
        return
