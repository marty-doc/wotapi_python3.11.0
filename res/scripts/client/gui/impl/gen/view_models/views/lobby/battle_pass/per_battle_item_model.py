# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/per_battle_item_model.py
from frameworks.wulf import ViewModel

class PerBattleItemModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(PerBattleItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getLabel(self):
        return self._getString(0)

    def setLabel(self, value):
        self._setString(0, value)
        return

    def getWinPoint(self):
        return self._getNumber(1)

    def setWinPoint(self, value):
        self._setNumber(1, value)
        return

    def getLosePoint(self):
        return self._getNumber(2)

    def setLosePoint(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(PerBattleItemModel, self)._initialize()
        self._addStringProperty('label', '')
        self._addNumberProperty('winPoint', 0)
        self._addNumberProperty('losePoint', 0)
        return
