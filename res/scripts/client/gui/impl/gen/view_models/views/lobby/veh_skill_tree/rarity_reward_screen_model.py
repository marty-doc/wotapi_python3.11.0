# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/rarity_reward_screen_model.py
from frameworks.wulf import ViewModel

class RarityRewardScreenModel(ViewModel):
    __slots__ = ('onClose', )

    def __init__(self, properties=3, commands=1):
        super(RarityRewardScreenModel, self).__init__(properties=properties, commands=commands)
        return

    def getName(self):
        return self._getString(0)

    def setName(self, value):
        self._setString(0, value)
        return

    def getTitle(self):
        return self._getString(1)

    def setTitle(self, value):
        self._setString(1, value)
        return

    def getRarity(self):
        return self._getString(2)

    def setRarity(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(RarityRewardScreenModel, self)._initialize()
        self._addStringProperty('name', '')
        self._addStringProperty('title', '')
        self._addStringProperty('rarity', '')
        self.onClose = self._addCommand('onClose')
        return
