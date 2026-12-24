# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/chapter_confirm_view_model.py
from frameworks.wulf import ViewModel

class ChapterConfirmViewModel(ViewModel):
    __slots__ = ('onAccept', 'onCancel')

    def __init__(self, properties=3, commands=2):
        super(ChapterConfirmViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getPrevChapter(self):
        return self._getNumber(0)

    def setPrevChapter(self, value):
        self._setNumber(0, value)
        return

    def getNextChapter(self):
        return self._getNumber(1)

    def setNextChapter(self, value):
        self._setNumber(1, value)
        return

    def getIsSwitchFromPostProgressionToExtraChapter(self):
        return self._getBool(2)

    def setIsSwitchFromPostProgressionToExtraChapter(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(ChapterConfirmViewModel, self)._initialize()
        self._addNumberProperty('prevChapter', 0)
        self._addNumberProperty('nextChapter', 0)
        self._addBoolProperty('isSwitchFromPostProgressionToExtraChapter', False)
        self.onAccept = self._addCommand('onAccept')
        self.onCancel = self._addCommand('onCancel')
        return
