# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friend_glade/ho_resources_view_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class State(Enum):
    AVAILABLE = 'Available'
    TIMER = 'Timer'
    NOTFAVORITE = 'NotFavorite'
    LIMIT = 'Limit'
    LIMITTIMER = 'LimitTimer'
    FINISHED = 'Finished'
    FINISHEDHIDDEN = 'FinishedHidden'


class HoResourcesViewModel(ViewModel):
    __slots__ = ('onCollect', 'onSetFavoriteFriend', 'onHideFinishedStatus')

    def __init__(self, properties=3, commands=3):
        super(HoResourcesViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return State(self._getString(0))

    def setState(self, value):
        self._setString(0, value.value)
        return

    def getCooldown(self):
        return self._getNumber(1)

    def setCooldown(self, value):
        self._setNumber(1, value)
        return

    def getCollectAmount(self):
        return self._getNumber(2)

    def setCollectAmount(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(HoResourcesViewModel, self)._initialize()
        self._addStringProperty('state', State.AVAILABLE.value)
        self._addNumberProperty('cooldown', 0)
        self._addNumberProperty('collectAmount', 0)
        self.onCollect = self._addCommand('onCollect')
        self.onSetFavoriteFriend = self._addCommand('onSetFavoriteFriend')
        self.onHideFinishedStatus = self._addCommand('onHideFinishedStatus')
        return
