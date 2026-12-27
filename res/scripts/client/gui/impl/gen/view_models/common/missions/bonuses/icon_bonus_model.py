# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py
from gui.impl.gen.view_models.common.missions.bonuses.bonus_model import BonusModel

class IconBonusModel(BonusModel):
    __slots__ = ()

    def __init__(self, properties=9, commands=0):
        super(IconBonusModel, self).__init__(properties=properties, commands=commands)
        return

    def getIcon(self):
        return self._getString(8)

    def setIcon(self, value):
        self._setString(8, value)
        return

    def _initialize(self):
        super(IconBonusModel, self)._initialize()
        self._addStringProperty('icon', '')
        return
