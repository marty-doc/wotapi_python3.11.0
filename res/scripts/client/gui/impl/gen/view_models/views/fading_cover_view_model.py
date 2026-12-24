# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/fading_cover_view_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class FadingCoverViewModel(ViewModel):
    __slots__ = ('onFadingOutComplete', 'onFadingInComplete')

    def __init__(self, properties=4, commands=2):
        super(FadingCoverViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getBackground(self):
        return self._getResource(0)

    def setBackground(self, value):
        self._setResource(0, value)
        return

    def getIsVisible(self):
        return self._getBool(1)

    def setIsVisible(self, value):
        self._setBool(1, value)
        return

    def getFadeInDuration(self):
        return self._getReal(2)

    def setFadeInDuration(self, value):
        self._setReal(2, value)
        return

    def getFadeOutDuration(self):
        return self._getReal(3)

    def setFadeOutDuration(self, value):
        self._setReal(3, value)
        return

    def _initialize(self):
        super(FadingCoverViewModel, self)._initialize()
        self._addResourceProperty('background', R.invalid())
        self._addBoolProperty('isVisible', False)
        self._addRealProperty('fadeInDuration', 0.0)
        self._addRealProperty('fadeOutDuration', 0.0)
        self.onFadingOutComplete = self._addCommand('onFadingOutComplete')
        self.onFadingInComplete = self._addCommand('onFadingInComplete')
        return
