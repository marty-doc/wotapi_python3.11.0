# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py
from gui.impl.gen.view_models.common.missions.bonuses.bonus_model import BonusModel

class RewardItemModel(BonusModel):
    __slots__ = ()
    SIZE_ADAPTIVE = 0
    SIZE_SMALL = 1
    SIZE_BIG = 2

    def __init__(self, properties=17, commands=0):
        super(RewardItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getNumber(8)

    def setId(self, value):
        self._setNumber(8, value)
        return

    def getItem(self):
        return self._getString(9)

    def setItem(self, value):
        self._setString(9, value)
        return

    def getUserName(self):
        return self._getString(10)

    def setUserName(self, value):
        self._setString(10, value)
        return

    def getIcon(self):
        return self._getString(11)

    def setIcon(self, value):
        self._setString(11, value)
        return

    def getType(self):
        return self._getString(12)

    def setType(self, value):
        self._setString(12, value)
        return

    def getBigIcon(self):
        return self._getString(13)

    def setBigIcon(self, value):
        self._setString(13, value)
        return

    def getOverlayType(self):
        return self._getString(14)

    def setOverlayType(self, value):
        self._setString(14, value)
        return

    def getIsCollectionEntity(self):
        return self._getBool(15)

    def setIsCollectionEntity(self, value):
        self._setBool(15, value)
        return

    def getItemType(self):
        return self._getNumber(16)

    def setItemType(self, value):
        self._setNumber(16, value)
        return

    def _initialize(self):
        super(RewardItemModel, self)._initialize()
        self._addNumberProperty('id', 0)
        self._addStringProperty('item', '')
        self._addStringProperty('userName', '')
        self._addStringProperty('icon', '')
        self._addStringProperty('type', '')
        self._addStringProperty('bigIcon', '')
        self._addStringProperty('overlayType', '')
        self._addBoolProperty('isCollectionEntity', False)
        self._addNumberProperty('itemType', 0)
        return
