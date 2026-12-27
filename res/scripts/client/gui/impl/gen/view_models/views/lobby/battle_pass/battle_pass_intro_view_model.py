# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/battle_pass_intro_view_model.py
from frameworks.wulf import Array, ViewModel

class BattlePassIntroViewModel(ViewModel):
    __slots__ = ('onViewLoaded', )

    def __init__(self, properties=1, commands=1):
        super(BattlePassIntroViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getSlides(self):
        return self._getArray(0)

    def setSlides(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getSlidesType():
        return unicode

    def _initialize(self):
        super(BattlePassIntroViewModel, self)._initialize()
        self._addArrayProperty('slides', Array())
        self.onViewLoaded = self._addCommand('onViewLoaded')
        return
