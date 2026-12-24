# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/common/selectable_reward_item_model.py
from frameworks.wulf import ViewModel

class SelectableRewardItemModel(ViewModel):
    __slots__ = ()
    STATE_NORMAL = 'state_normal'
    STATE_LIMITED = 'state_limited'
    STATE_RECEIVED = 'state_received'

    def __init__(self, properties=5, commands=0):
        super(SelectableRewardItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getCount(self):
        return self._getNumber(1)

    def setCount(self, value):
        self._setNumber(1, value)
        return

    def getStorageCount(self):
        return self._getNumber(2)

    def setStorageCount(self, value):
        self._setNumber(2, value)
        return

    def getPackSize(self):
        return self._getNumber(3)

    def setPackSize(self, value):
        self._setNumber(3, value)
        return

    def getState(self):
        return self._getString(4)

    def setState(self, value):
        self._setString(4, value)
        return

    def _initialize(self):
        super(SelectableRewardItemModel, self)._initialize()
        self._addStringProperty('type', '')
        self._addNumberProperty('count', 0)
        self._addNumberProperty('storageCount', 0)
        self._addNumberProperty('packSize', 1)
        self._addStringProperty('state', 'state_normal')
        return
