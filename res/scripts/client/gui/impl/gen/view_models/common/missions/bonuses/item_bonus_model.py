# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/missions/bonuses/item_bonus_model.py
from gui.impl.gen.view_models.common.missions.bonuses.bonus_model import BonusModel

class ItemBonusModel(BonusModel):
    __slots__ = ()

    def __init__(self, properties=10, commands=0):
        super(ItemBonusModel, self).__init__(properties=properties, commands=commands)
        return

    def getItem(self):
        return self._getString(8)

    def setItem(self, value):
        self._setString(8, value)
        return

    def getOverlayType(self):
        return self._getString(9)

    def setOverlayType(self, value):
        self._setString(9, value)
        return

    def _initialize(self):
        super(ItemBonusModel, self)._initialize()
        self._addStringProperty('item', '')
        self._addStringProperty('overlayType', '')
        return
