# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/impl/gen/view_models/views/lobby/post_battle/score_item_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class ScoreTypeEnum(Enum):
    DAMAGECAUSED = 'damage_caused'
    DESTROYED = 'destroyed'
    SPOTANDDAMAGEASSIST = 'spot_and_damage_assist'
    BASEDEFENDED = 'base_defended'
    DELIVERED = 'delivered'
    ABILITYASSIST = 'ability_assist'
    RAM = 'ram'


class ScoreItemModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(ScoreItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return ScoreTypeEnum(self._getString(0))

    def setType(self, value):
        self._setString(0, value.value)
        return

    def getScore(self):
        return self._getNumber(1)

    def setScore(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(ScoreItemModel, self)._initialize()
        self._addStringProperty('type', ScoreTypeEnum.DAMAGECAUSED.value)
        self._addNumberProperty('score', 0)
        return
