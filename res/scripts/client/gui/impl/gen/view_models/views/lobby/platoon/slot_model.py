# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py
from enum import Enum, IntEnum
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.platoon.player_model import PlayerModel
from gui.impl.gen.view_models.views.lobby.platoon.slot_label_element_model import SlotLabelElementModel

class PrebattleType(Enum):
    SQUAD = 'squad'
    EVENT = 'event'
    COMP7 = 'comp7'
    BATTLEROYAL = 'battle_royal'
    EPIC = 'epic'
    MAPBOX = 'mapbox'


class ErrorType(IntEnum):
    NONE = 0
    MODEOFFLINE = 1


class SlotModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=12, commands=0):
        super(SlotModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def player(self):
        return self._getViewModel(0)

    @staticmethod
    def getPlayerType():
        return PlayerModel

    def getPrebattleType(self):
        return PrebattleType(self._getString(1))

    def setPrebattleType(self, value):
        self._setString(1, value.value)
        return

    def getSlotId(self):
        return self._getNumber(2)

    def setSlotId(self, value):
        self._setNumber(2, value)
        return

    def getIsSearching(self):
        return self._getBool(3)

    def setIsSearching(self, value):
        self._setBool(3, value)
        return

    def getSearchStartTime(self):
        return self._getNumber(4)

    def setSearchStartTime(self, value):
        self._setNumber(4, value)
        return

    def getIsEmpty(self):
        return self._getBool(5)

    def setIsEmpty(self, value):
        self._setBool(5, value)
        return

    def getIsDisabled(self):
        return self._getBool(6)

    def setIsDisabled(self, value):
        self._setBool(6, value)
        return

    def getIsInBattle(self):
        return self._getBool(7)

    def setIsInBattle(self, value):
        self._setBool(7, value)
        return

    def getInfoText(self):
        return self._getString(8)

    def setInfoText(self, value):
        self._setString(8, value)
        return

    def getEstimatedTime(self):
        return self._getString(9)

    def setEstimatedTime(self, value):
        self._setString(9, value)
        return

    def getErrorType(self):
        return ErrorType(self._getNumber(10))

    def setErrorType(self, value):
        self._setNumber(10, value.value)
        return

    def getSlotLabelElements(self):
        return self._getArray(11)

    def setSlotLabelElements(self, value):
        self._setArray(11, value)
        return

    @staticmethod
    def getSlotLabelElementsType():
        return SlotLabelElementModel

    def _initialize(self):
        super(SlotModel, self)._initialize()
        self._addViewModelProperty('player', PlayerModel())
        self._addStringProperty('prebattleType')
        self._addNumberProperty('slotId', 0)
        self._addBoolProperty('isSearching', False)
        self._addNumberProperty('searchStartTime', 0)
        self._addBoolProperty('isEmpty', False)
        self._addBoolProperty('isDisabled', False)
        self._addBoolProperty('isInBattle', False)
        self._addStringProperty('infoText', '')
        self._addStringProperty('estimatedTime', '')
        self._addNumberProperty('errorType')
        self._addArrayProperty('slotLabelElements', Array())
        return
