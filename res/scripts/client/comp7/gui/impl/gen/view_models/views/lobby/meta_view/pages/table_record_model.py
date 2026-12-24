# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/table_record_model.py
from comp7.gui.impl.gen.view_models.views.lobby.enums import Rank
from frameworks.wulf import ViewModel

class TableRecordModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=8, commands=0):
        super(TableRecordModel, self).__init__(properties=properties, commands=commands)
        return

    def getPosition(self):
        return self._getNumber(0)

    def setPosition(self, value):
        self._setNumber(0, value)
        return

    def getBattlesCount(self):
        return self._getNumber(1)

    def setBattlesCount(self, value):
        self._setNumber(1, value)
        return

    def getRank(self):
        return Rank(self._getNumber(2))

    def setRank(self, value):
        self._setNumber(2, value.value)
        return

    def getUserName(self):
        return self._getString(3)

    def setUserName(self, value):
        self._setString(3, value)
        return

    def getClanTag(self):
        return self._getString(4)

    def setClanTag(self, value):
        self._setString(4, value)
        return

    def getClanTagColor(self):
        return self._getString(5)

    def setClanTagColor(self, value):
        self._setString(5, value)
        return

    def getScore(self):
        return self._getNumber(6)

    def setScore(self, value):
        self._setNumber(6, value)
        return

    def getSpaID(self):
        return self._getNumber(7)

    def setSpaID(self, value):
        self._setNumber(7, value)
        return

    def _initialize(self):
        super(TableRecordModel, self)._initialize()
        self._addNumberProperty('position', 0)
        self._addNumberProperty('battlesCount', 0)
        self._addNumberProperty('rank')
        self._addStringProperty('userName', '')
        self._addStringProperty('clanTag', '')
        self._addStringProperty('clanTagColor', '')
        self._addNumberProperty('score', 0)
        self._addNumberProperty('spaID', 0)
        return
