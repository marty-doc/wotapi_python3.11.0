# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/buy_chapter_model.py
from frameworks.wulf import ViewModel

class BuyChapterModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(BuyChapterModel, self).__init__(properties=properties, commands=commands)
        return

    def getChapterID(self):
        return self._getNumber(0)

    def setChapterID(self, value):
        self._setNumber(0, value)
        return

    def getHasStarterPack(self):
        return self._getBool(1)

    def setHasStarterPack(self, value):
        self._setBool(1, value)
        return

    def getIsExtra(self):
        return self._getBool(2)

    def setIsExtra(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(BuyChapterModel, self)._initialize()
        self._addNumberProperty('chapterID', 0)
        self._addBoolProperty('hasStarterPack', False)
        self._addBoolProperty('isExtra', False)
        return
